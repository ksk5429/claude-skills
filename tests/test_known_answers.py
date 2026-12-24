"""Known-answer tests for the scripts of the imported skills.

Run: python -m unittest discover tests
Needs: numpy scipy pandas statsmodels pint uncertainties pydoe
"""
import importlib.util
import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent / "skills"


def load(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, SKILLS / path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def run(path, *arguments):
    done = subprocess.run([sys.executable, str(SKILLS / path), *arguments],
                          capture_output=True, text=True, encoding="utf-8", check=True)
    return json.loads(done.stdout)


class KnownAnswers(unittest.TestCase):
    def test_one_ksi_in_megapascal(self):
        got = run("uncertainty-and-units/scripts/convert_units.py",
                  "--value", "1", "--unit", "ksi", "--to", "MPa")
        self.assertAlmostEqual(got["value"], 6.894757293168, places=9)

    def test_uncertainty_of_a_ratio(self):
        # F = 10000 +- 100 and A = 100 +- 1: both 1 percent, so F / A = 100 +- sqrt(2).
        got = run("uncertainty-and-units/scripts/propagate_uncertainty.py",
                  "--expression", "F / A", "--variable", "F=10000,100", "--variable", "A=100,1",
                  "--trials", "200000", "--seed", "1", "--format", "json")
        self.assertAlmostEqual(got["gum_framework"]["value"], 100.0, places=9)
        self.assertAlmostEqual(got["gum_framework"]["combined_standard_uncertainty"], math.sqrt(2), places=9)
        self.assertAlmostEqual(got["monte_carlo"]["standard_uncertainty"], math.sqrt(2), delta=0.02)

    def test_sample_size_of_a_two_sample_t_test(self):
        # Cohen (1988), table 2.4.1: d = 0.5, two-sided alpha = 0.05, power = 0.80 needs 64 per group.
        power = load("statistical-power/scripts/power.py")
        self.assertEqual(power.sample_size("t_ind", 0.5, alpha=0.05, power=0.80), 64)

    def test_simulated_power_agrees_with_the_closed_form(self):
        closed = load("statistical-power/scripts/power.py").power("t_ind", 0.5, nobs1=64)
        simulate = load("statistical-power/scripts/simulate_power.py")
        got = simulate.simulate_power(simulate.example_two_group_difference(0.5), 64, n_sims=2000, seed=1)
        self.assertAlmostEqual(got.power, closed, delta=0.03)

    def test_two_level_factorial_is_balanced_and_orthogonal(self):
        design = load("experimental-design/scripts/doe_designs.py").two_level_factorial(
            {"load": (-1, 1), "rate": (-1, 1), "depth": (-1, 1)}, randomize=False)
        table = design[["load", "rate", "depth"]].to_numpy()
        self.assertEqual(len(table), 8)
        self.assertEqual((table.T @ table).tolist(), [[8, 0, 0], [0, 8, 0], [0, 0, 8]])


if __name__ == "__main__":
    unittest.main()
