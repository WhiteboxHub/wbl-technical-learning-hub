# Instructor-Only Reference Solutions (`course/solutions/`)

> [!CAUTION]
> **Instructor Only — Do NOT share or expose these files during Student Mode (`/practice-statistics` or `setup.sh --student`).**

These files contain completed reference implementations for the three starter labs in `exercises/`:

| Starter Exercise | Reference Solution | Topics |
| :--- | :--- | :--- |
| `exercises/exercise_01_distributions.py` | [solution_01_distributions.py](solution_01_distributions.py) | Topic 1: Distribution Shapes & ML Guidance |
| `exercises/exercise_02_spread_and_bayes.py` | [solution_02_spread_and_bayes.py](solution_02_spread_and_bayes.py) | Topics 2 & 3: Spread & 10,000-Case Bayes |
| `exercises/exercise_03_sampling_and_signal.py` | [solution_03_sampling_and_signal.py](solution_03_sampling_and_signal.py) | Topics 4 & 5: Sampling Bias & Signal vs. Noise |

Run automated verification of all demos and reference solutions from the repository root:

```bash
python3 -m unittest discover -s exercises/tests -v
```

