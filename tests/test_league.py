"""Behavioral tests for the league command and apex_engine.league module."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from apex_engine.game import ROOT
from apex_engine.stand import verify_replay


class LeagueCommandTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.output = Path(self.temp.name) / "league_out"
        self.scenario = str(ROOT / "scenarios" / "protocol_fixture.json")

    def tearDown(self):
        self.temp.cleanup()

    def run_cli(self, args):
        cmd = [sys.executable, "-m", "apex_engine", "league"] + args
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result

    def test_league_cli_ordinary_run(self):
        result = self.run_cli([
            "--player", "h=heuristic",
            "--player", "r=random",
            "--scenario", self.scenario,
            "--games", "2",
            "--seed", "1",
            "--move-timeout", "10",
            "--output", str(self.output)
        ])
        self.assertEqual(result.returncode, 0, result.stderr)
        summary_path = self.output / "summary.json"
        self.assertTrue(summary_path.exists())
        summary = json.loads(summary_path.read_text())
        self.assertIn("standings", summary)
        self.assertIn("matches", summary)
        self.assertEqual(len(summary["standings"]), 2)
        self.assertEqual(len(summary["matches"]), 2)

        for s in summary["standings"]:
            self.assertIn("name", s)
            self.assertIn("games", s)
            self.assertIn("wins", s)
            self.assertIn("losses", s)
            self.assertIn("draws", s)
            self.assertIn("forfeits", s)
            self.assertIn("points", s)

        points = [s["points"] for s in summary["standings"]]
        self.assertEqual(points, sorted(points, reverse=True))

        for m in summary["matches"]:
            self.assertIn("scenario", m)
            self.assertIn("players", m)
            self.assertIn("winner", m)
            self.assertIn("forfeit", m)
            self.assertIn("reason", m)
            self.assertIn("replay", m)
            replay_path = self.output / m["replay"]
            self.assertTrue(replay_path.exists())
            replay_data = json.loads(replay_path.read_text())
            self.assertTrue(verify_replay(replay_data)["verified"] or "finished" in verify_replay(replay_data))

    def test_league_cli_odd_games_fails(self):
        result = self.run_cli([
            "--player", "h=heuristic",
            "--player", "r=random",
            "--scenario", self.scenario,
            "--games", "3",
            "--output", str(self.output)
        ])
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())

    def test_league_cli_existing_output_fails(self):
        self.output.mkdir(parents=True)
        result = self.run_cli([
            "--player", "h=heuristic",
            "--player", "r=random",
            "--scenario", self.scenario,
            "--games", "2",
            "--output", str(self.output)
        ])
        self.assertNotEqual(result.returncode, 0)

    def test_league_cli_duplicate_player_names_fails(self):
        result = self.run_cli([
            "--player", "p=heuristic",
            "--player", "p=random",
            "--scenario", self.scenario,
            "--games", "2",
            "--output", str(self.output)
        ])
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())

    def test_league_cli_too_few_players_fails(self):
        result = self.run_cli([
            "--player", "h=heuristic",
            "--scenario", self.scenario,
            "--games", "2",
            "--output", str(self.output)
        ])
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())

    def test_league_cli_seed_reproducibility(self):
        out1 = self.output / "run1"
        out2 = self.output / "run2"
        res1 = self.run_cli([
            "--player", "h=heuristic", "--player", "r=random",
            "--scenario", self.scenario, "--games", "2", "--seed", "99", "--output", str(out1)
        ])
        res2 = self.run_cli([
            "--player", "h=heuristic", "--player", "r=random",
            "--scenario", self.scenario, "--games", "2", "--seed", "99", "--output", str(out2)
        ])
        self.assertEqual(res1.returncode, 0)
        self.assertEqual(res2.returncode, 0)
        sum1 = json.loads((out1 / "summary.json").read_text())
        sum2 = json.loads((out2 / "summary.json").read_text())
        self.assertEqual(sum1["standings"], sum2["standings"])
        for m1, m2 in zip(sum1["matches"], sum2["matches"]):
            r1 = json.loads((out1 / m1["replay"]).read_text())
            r2 = json.loads((out2 / m2["replay"]).read_text())
            self.assertEqual(r1["final_hash"], r2["final_hash"])

    def test_league_cli_cmd_player_success(self):
        script = (
            "import sys, json; "
            "data = json.load(sys.stdin); "
            "req = data.get('request'); "
            "actions = req.get('legal_actions') if req else []; "
            "action_id = actions[0]['action_id'] if actions else '0'*64; "
            "print(json.dumps({'action_id': action_id}))"
        )
        cmd_str = f"{sys.executable} -c {json.dumps(script)}"
        result = self.run_cli([
            "--player", f"mycmd=cmd:{cmd_str}",
            "--player", "r=random",
            "--scenario", self.scenario,
            "--games", "2",
            "--seed", "1",
            "--output", str(self.output)
        ])
        self.assertEqual(result.returncode, 0, result.stderr)
        summary = json.loads((self.output / "summary.json").read_text())
        mycmd_stat = next(s for s in summary["standings"] if s["name"] == "mycmd")
        self.assertEqual(mycmd_stat["forfeits"], 0)

    def test_league_cli_cmd_player_timeout_forfeit(self):
        script = "import time; time.sleep(5); print('{\"action_id\": \"0\"*64}')"
        cmd_str = f"{sys.executable} -c {json.dumps(script)}"
        result = self.run_cli([
            "--player", f"slacker=cmd:{cmd_str}",
            "--player", "r=random",
            "--scenario", self.scenario,
            "--games", "2",
            "--seed", "1",
            "--move-timeout", "0.2",
            "--output", str(self.output)
        ])
        summary = json.loads((self.output / "summary.json").read_text())
        slacker_stat = next(s for s in summary["standings"] if s["name"] == "slacker")
        self.assertGreater(slacker_stat["forfeits"], 0)

    def test_league_cli_cmd_player_crash_forfeit(self):
        script = "import sys; sys.exit(1)"
        cmd_str = f"{sys.executable} -c {json.dumps(script)}"
        result = self.run_cli([
            "--player", f"crasher=cmd:{cmd_str}",
            "--player", "r=random",
            "--scenario", self.scenario,
            "--games", "2",
            "--seed", "1",
            "--output", str(self.output)
        ])
        summary = json.loads((self.output / "summary.json").read_text())
        crasher_stat = next(s for s in summary["standings"] if s["name"] == "crasher")
        self.assertGreater(crasher_stat["forfeits"], 0)
