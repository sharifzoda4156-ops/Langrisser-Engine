"""League tournament runner between internal and external players."""
import json
import random
import subprocess
import time
from pathlib import Path

from . import __version__
from .agents import choose_action, submission
from .game import decision_bound, integer, validate_config, fidelity, current_player
from .stand import Stand, verify_replay


def parse_players(player_args):
    participants = []
    seen_names = set()
    for arg in player_args:
        if "=" not in arg:
            raise ValueError(f"invalid player argument format: {arg} (expected NAME=SPEC)")
        name, spec = arg.split("=", 1)
        name = name.strip()
        spec = spec.strip()
        if not name:
            raise ValueError("player name cannot be empty")
        if name in seen_names:
            raise ValueError(f"duplicate player name: {name}")
        seen_names.add(name)
        if spec not in ("random", "heuristic") and not spec.startswith("cmd:"):
            raise ValueError(f"unknown player spec for {name}: {spec}")
        participants.append((name, spec))
    if len(participants) < 2:
        raise ValueError("at least two participants are required")
    return participants


def run_league(player_args, scenarios, games, seed, move_timeout, output):
    integer(games, "games", 2, 10000)
    if games % 2 != 0:
        raise ValueError("games must be an even number")
    integer(seed, "seed", 0, 2**63 - 1)
    if move_timeout <= 0:
        raise ValueError("move-timeout must be positive")

    participants = parse_players(player_args)
    if not scenarios:
        scenarios = [str(ROOT / "scenarios" / "protocol_fixture.json")]
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)

    rng = random.Random(seed)
    standings = {name: {"name": name, "games": 0, "wins": 0, "losses": 0, "draws": 0, "forfeits": 0, "points": 0.0}
                 for name, _ in participants}

    matches_result = []
    match_index = 0

    pairs = []
    for i in range(len(participants)):
        for j in range(i + 1, len(participants)):
            pairs.append((participants[i], participants[j]))

    config = None
    for scenario_path in scenarios:
        config_path = Path(scenario_path)
        if not config_path.exists():
            raise FileNotFoundError(f"scenario not found: {scenario_path}")
        config = validate_config(json.loads(config_path.read_text()))

        for (p0, p1) in pairs:
            p0_name, p0_spec = p0
            p1_name, p1_spec = p1

            half = games // 2
            for g in range(games):
                if (g // half) % 2 == 0:
                    current_p0, current_p1 = p0, p1
                else:
                    current_p0, current_p1 = p1, p0

                cp0_name, cp0_spec = current_p0
                cp1_name, cp1_spec = current_p1

                match_db = output / f"match_{match_index:03d}.sqlite3"
                stand = Stand(match_db)
                match_info = stand.create_match(config)
                match_id = match_info["match_id"]

                game_seed = rng.randint(0, 2**63 - 1)
                game_rng = random.Random(game_seed)

                forfeit_info = None
                winner_name = None
                reason = None
                bound = decision_bound(config)

                for step in range(bound + 2):
                    replay_snap = stand.get_replay(match_id)
                    state = replay_snap["final_state"]
                    player_turn = current_player(config, state)
                    if player_turn is None:
                        break

                    envelope = stand.get_decision_request(match_id, player_turn)
                    if envelope["finished"]:
                        break

                    actor_name, actor_spec = current_p0 if player_turn == 0 else current_p1
                    opponent_name = cp1_name if player_turn == 0 else cp0_name

                    action_id = None
                    try:
                        if actor_spec in ("random", "heuristic"):
                            action = choose_action(envelope["request"], actor_spec, game_rng)
                            action_id = action["action_id"]
                        elif actor_spec.startswith("cmd:"):
                            cmd_str = actor_spec[4:]
                            input_json = json.dumps(envelope)
                            proc = subprocess.run(
                                cmd_str,
                                input=input_json,
                                capture_output=True,
                                text=True,
                                timeout=move_timeout,
                                shell=True
                            )
                            if proc.returncode != 0:
                                forfeit_info = (actor_name, opponent_name, f"nonzero exit code {proc.returncode}")
                                break
                            out_text = proc.stdout.strip()
                            if not out_text:
                                forfeit_info = (actor_name, opponent_name, "empty stdout")
                                break
                            parsed = None
                            try:
                                parsed = json.loads(out_text)
                            except json.JSONDecodeError:
                                for line in out_text.splitlines():
                                    line = line.strip()
                                    if line.startswith("{"):
                                        try:
                                            parsed = json.loads(line)
                                            break
                                        except json.JSONDecodeError:
                                            pass
                            if parsed is None or not isinstance(parsed, dict) or "action_id" not in parsed or not isinstance(parsed["action_id"], str):
                                forfeit_info = (actor_name, opponent_name, "invalid json output")
                                break
                            action_id = parsed["action_id"]
                        else:
                            forfeit_info = (actor_name, opponent_name, f"unknown spec {actor_spec}")
                            break

                        sub = submission(envelope, action_id)
                        stand.submit_action(match_id, sub)
                    except subprocess.TimeoutExpired:
                        forfeit_info = (actor_name, opponent_name, "timeout")
                        break
                    except Exception as e:
                        forfeit_info = (actor_name, opponent_name, f"execution error: {e}")
                        break

                final_replay = stand.get_replay(match_id)
                verify_replay(final_replay)

                replay_filename = f"replay_{match_index:03d}.json"
                (output / replay_filename).write_text(json.dumps(final_replay, indent=2) + "\n")

                if match_db.exists():
                    match_db.unlink()

                forfeit_name = None
                if forfeit_info:
                    forfait_name, winner_name, reason = forfeit_info
                    standings[forfait_name]["games"] += 1
                    standings[forfait_name]["losses"] += 1
                    standings[forfait_name]["forfeits"] += 1
                    standings[winner_name]["games"] += 1
                    standings[winner_name]["wins"] += 1
                    standings[winner_name]["points"] += 1.0
                else:
                    outcome = final_replay["final_state"]["battle"]["outcome"]
                    if outcome == 0:
                        winner_name = cp0_name
                        standings[cp0_name]["games"] += 1
                        standings[cp0_name]["wins"] += 1
                        standings[cp0_name]["points"] += 1.0
                        standings[cp1_name]["games"] += 1
                        standings[cp1_name]["losses"] += 1
                    elif outcome == 1:
                        winner_name = cp1_name
                        standings[cp1_name]["games"] += 1
                        standings[cp1_name]["wins"] += 1
                        standings[cp1_name]["points"] += 1.0
                        standings[cp0_name]["games"] += 1
                        standings[cp0_name]["losses"] += 1
                    else:
                        winner_name = None
                        standings[cp0_name]["games"] += 1
                        standings[cp0_name]["draws"] += 1
                        standings[cp0_name]["points"] += 0.5
                        standings[cp1_name]["games"] += 1
                        standings[cp1_name]["draws"] += 1
                        standings[cp1_name]["points"] += 0.5

                matches_result.append({
                    "scenario": scenario_path,
                    "players": [cp0_name, cp1_name],
                    "winner": winner_name,
                    "forfeit": forfeit_name,
                    "reason": reason,
                    "replay": replay_filename
                })
                match_index += 1

    sorted_standings = sorted(
        standings.values(),
        key=lambda s: (-s["points"], -s["wins"], s["name"])
    )

    summary = {
        "ruleset": config["ruleset"] if config else "synthetic_fixture",
        "engine_version": __version__,
        "fidelity": fidelity(config) if config else "synthetic_fixture",
        "seed": seed,
        "players": [p[0] for p in participants],
        "standings": sorted_standings,
        "matches": matches_result
    }

    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary
