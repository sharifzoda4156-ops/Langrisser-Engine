import json
import tempfile
import unittest
from pathlib import Path

from apex_engine.league import run_league
from apex_engine.stand import verify_replay
from apex_engine.game import ROOT


class LeagueTests(unittest.TestCase):
    def test_league_successful_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "league_run"
            scenario = str(ROOT / "scenarios" / "protocol_fixture.json")
            summary = run_league(
                scenario_paths=[scenario],
                snapshot=None,
                player_specs=["h=heuristic", "r=random"],
                games=2,
                seed=42,
                move_timeout=5.0,
                output_dir=out,
            )
            self.assertIn("standings", summary)
            self.assertIn("matches", summary)
            self.assertEqual(len(summary["standings"]), 2)
            self.assertEqual(len(summary["matches"]), 2)

            self.assertTrue((out / "summary.json").exists())
            for match in summary["matches"]:
                replay_path = out / match["replay"]
                self.assertTrue(replay_path.exists())
                replay_data = json.loads(replay_path.read_text())
                verify_result = verify_replay(replay_data)
                self.assertTrue(verify_result["verified"])

    def test_league_with_external_cmd_player(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "league_cmd"
            scenario = str(ROOT / "scenarios" / "protocol_fixture.json")
            # Simple python command that picks the first legal action
            cmd_spec = 'cmd:python3 -c "import sys, json; req = json.loads(sys.stdin.read()); print(json.dumps({\'action_id\': req[\'request\'][\'legal_actions\'][0][\'action_id\']}))"'
            summary = run_league(
                scenario_paths=[scenario],
                snapshot=None,
                player_specs=["h=heuristic", "ext=" + cmd_spec],
                games=2,
                seed=1,
                move_timeout=5.0,
                output_dir=out,
            )
            self.assertEqual(len(summary["standings"]), 2)
            self.assertEqual(len(summary["matches"]), 2)
            self.assertTrue((out / "summary.json").exists())

    def test_league_forfeit_on_crash(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "league_forfeit"
            scenario = str(ROOT / "scenarios" / "protocol_fixture.json")
            # Command that exits with error code 1
            cmd_spec = 'cmd:python3 -c "import sys; sys.exit(1)"'
            summary = run_league(
                scenario_paths=[scenario],
                snapshot=None,
                player_specs=["h=heuristic", "bad=" + cmd_spec],
                games=2,
                seed=1,
                move_timeout=5.0,
                output_dir=out,
            )
            # 'bad' player should have forfeits > 0
            bad_standing = next(s for s in summary["standings"] if s["name"] == "bad")
            self.assertGreater(bad_standing["forfeits"], 0)
            self.assertGreater(bad_standing["losses"], 0)

    def test_league_output_directory_exists_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "exists"
            out.mkdir()
            scenario = str(ROOT / "scenarios" / "protocol_fixture.json")
            with self.assertRaises(Exception):
                run_league(
                    scenario_paths=[scenario],
                    snapshot=None,
                    player_specs=["h=heuristic", "r=random"],
                    games=2,
                    seed=1,
                    move_timeout=5.0,
                    output_dir=out,
                )

    def test_league_invalid_games_or_players(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "invalid"
            scenario = str(ROOT / "scenarios" / "protocol_fixture.json")
            # Odd games
            with self.assertRaises(ValueError):
                run_league(
                    scenario_paths=[scenario],
                    snapshot=None,
                    player_specs=["h=heuristic", "r=random"],
                    games=3,
                    seed=1,
                    move_timeout=5.0,
                    output_dir=out,
                )
            # Single player
            with self.assertRaises(ValueError):
                run_league(
                    scenario_paths=[scenario],
                    snapshot=None,
                    player_specs=["h=heuristic"],
                    games=2,
                    seed=1,
                    move_timeout=5.0,
                    output_dir=out,
                )
