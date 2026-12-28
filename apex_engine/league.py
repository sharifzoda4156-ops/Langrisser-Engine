"""Tournament league runner for random, heuristic, and external command players."""
import json
import random
import shlex
import subprocess
import time
from pathlib import Path

from .agents import choose_action, submission
from .game import ROOT, current_player, integer, validate_config
from . import __version__
from .stand import Stand, verify_replay


def parse_player_arg(spec):
    if "=" not in spec:
        raise ValueError("player specification must be in format NAME=SPEC (e.g. h=heuristic)")
    name, p_type = spec.split("=", 1)
    name = name.strip()
    p_type = p_type.strip()
    if not name:
        raise ValueError("player name cannot be empty")
    if p_type not in ("random", "heuristic") and not p_type.startswith("cmd:"):
        raise ValueError(f"unknown player type: {p_type}")
    return name, p_type


def run_league(scenario_paths, snapshot, player_specs, games, seed, move_timeout, output_dir):
    integer(games, "games", 2, 100000)
    if games % 2 != 0:
        raise ValueError("games must be an even number")
    integer(seed, "seed", 0, 2**63 - 1)
    if move_timeout <= 0:
        raise ValueError("move-timeout must be positive")

    if not player_specs or len(player_specs) < 2:
        raise ValueError("at least two participants required")

    players = []
    seen_names = set()
    for spec in player_specs:
        name, p_type = parse_player_arg(spec)
        if name in seen_names:
            raise ValueError(f"duplicate player name: {name}")
        seen_names.add(name)
        players.append((name, p_type))

    if not scenario_paths:
        scenario_paths = [str(ROOT / "scenarios" / "protocol_fixture.json")]

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=False)

    stand = Stand(str(output / "league.sqlite3"))
    rng = random.Random(seed)

    standings = {
        name: {
            "name": name,
            "games": 0,
            "wins": 0,
            "losses": 0,
            "draws": 0,
            "forfeits": 0,
            "points": 0.0,
        }
        for name, _ in players
    }

    matches_record = []
    match_index = 0

    for scenario_idx, scenario_path in enumerate(scenario_paths):
        scenario_file = Path(scenario_path)
        scenario_config = json.loads(scenario_file.read_text())
        scenario_config = validate_config(scenario_config)
        if snapshot:
            from .content import bind_snapshot
            scenario_config = bind_snapshot(scenario_config, json.loads(Path(snapshot).read_text()))

        # Round-robin pairs (all unordered pairs of distinct players)
        for i in range(len(players)):
            for j in range(i + 1, len(players)):
                p_a_name, p_a_type = players[i]
                p_b_name, p_b_type = players[j]

                half = games // 2
                for g in range(games):
                    if g < half:
                        side0_name, side0_type = p_a_name, p_a_type
                        side1_name, side1_type = p_b_name, p_b_type
                    else:
                        side0_name, side0_type = p_b_name, p_b_type
                        side1_name, side1_type = p_a_name, p_a_type

                    game_seed = seed + scenario_idx * 100000 + i * 10000 + j * 1000 + g
                    game_rng = random.Random(game_seed)

                    match_id = stand.create_match(scenario_config)["match_id"]
                    forfeit_player = None
                    forfeit_reason = None

                    while True:
                        replay = stand.get_replay(match_id)
                        player = current_player(scenario_config, replay["final_state"])
                        if player is None:
                            break

                        current_name = side0_name if player == 0 else side1_name
                        current_type = side0_type if player == 0 else side1_type

                        envelope = stand.get_decision_request(match_id, player)
                        request = envelope["request"]

                        action_id = None
                        try:
                            if current_type in ("random", "heuristic"):
                                action = choose_action(request, current_type, game_rng)
                                action_id = action["action_id"]
                            elif current_type.startswith("cmd:"):
                                cmd_str = current_type[4:]
                                res = subprocess.run(
                                    shlex.split(cmd_str),
                                    input=json.dumps(envelope),
                                    text=True,
                                    capture_output=True,
                                    timeout=move_timeout,
                                )
                                if res.returncode != 0:
                                    raise RuntimeError(f"command exited with code {res.returncode}: {res.stderr.strip()}")
                                output_data = json.loads(res.stdout)
                                if not isinstance(output_data, dict) or "action_id" not in output_data:
                                    raise ValueError("command output missing action_id")
                                action_id = output_data["action_id"]
                                if not any(a["action_id"] == action_id for a in request["legal_actions"]):
                                    raise ValueError(f"action_id {action_id} not in legal actions")
                            else:
                                raise ValueError(f"unknown player type {current_type}")
                        except Exception as err:
                            forfeit_player = current_name
                            forfeit_reason = str(err)
                            break

                        stand.submit_action(match_id, submission(envelope, action_id))

                    final_replay = stand.get_replay(match_id)
                    verify_replay(final_replay)

                    replay_filename = f"replay_{match_index:05d}.json"
                    (output / replay_filename).write_text(json.dumps(final_replay, indent=2) + "\n")

                    winner_name = None
                    if forfeit_player is not None:
                        # Technical defeat: opponent wins
                        winner_name = side1_name if forfeit_player == side0_name else side0_name
                        standings[forfeit_player]["games"] += 1
                        standings[forfeit_player]["losses"] += 1
                        standings[forfeit_player]["forfeits"] += 1

                        standings[winner_name]["games"] += 1
                        standings[winner_name]["wins"] += 1
                        standings[winner_name]["points"] += 1.0
                    else:
                        outcome = final_replay["final_state"]["battle"]["outcome"]
                        standings[side0_name]["games"] += 1
                        standings[side1_name]["games"] += 1
                        if outcome == 0:
                            winner_name = side0_name
                            standings[side0_name]["wins"] += 1
                            standings[side0_name]["points"] += 1.0
                            standings[side1_name]["losses"] += 1
                        elif outcome == 1:
                            winner_name = side1_name
                            standings[side1_name]["wins"] += 1
                            standings[side1_name]["points"] += 1.0
                            standings[side0_name]["losses"] += 1
                        else:
                            standings[side0_name]["draws"] += 1
                            standings[side0_name]["points"] += 0.5
                            standings[side1_name]["draws"] += 1
                            standings[side1_name]["points"] += 0.5

                    matches_record.append({
                        "scenario": scenario_path,
                        "players": [side0_name, side1_name],
                        "winner": winner_name,
                        "forfeit": forfeit_player,
                        "reason": forfeit_reason,
                        "replay": replay_filename,
                    })
                    match_index += 1

    sorted_standings = sorted(
        standings.values(),
        key=lambda s: (s["points"], s["wins"], s["name"]),
        reverse=True,
    )
    # Adjust tie-breaker if needed: points desc, wins desc, name asc (name asc needs reverse=False for name, or sort with key).
    # Better sorting: primary points desc, secondary wins desc, tertiary name asc.
    sorted_standings = sorted(
        standings.values(),
        key=lambda s: (-s["points"], -s["wins"], s["name"]),
    )

    summary = {
        "standings": sorted_standings,
        "matches": matches_record,
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary
