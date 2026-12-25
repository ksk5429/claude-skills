# claude-skills

Agent skills for geotechnical and structural engineering research: digital twins of foundations and structures, digital image correlation, operational modal analysis, state estimation and uncertainty quantification.

Each skill is a folder `skills/<name>/` with a `SKILL.md` (YAML front matter: `name`, `description`) and optional `scripts/`, `references/` and `assets/`.

## Status

| | |
|---|---|
| Stage | Six imported skills; none written for this collection yet |
| Works today | The six are identical to the current upstream version (21 Dec 2026). Upstream's own tests ran on these copies: 312 passed, 1 skipped, 1 failed because Windows has no file mode 0600 (statsmodels with `PYTHONUTF8=1`). Five known-answer tests in `tests/` check the scripts of three skills on every push (Python 3.12 and 3.14) |
| Not yet | No skill for digital twins, image correlation, modal analysis or state estimation. The upstream tests are not part of this repository |
| Last checked | 25 Dec 2026, by an AI agent (Windows, Python 3.12, pymc 6.3.2, statsmodels 0.15.0, sympy 1.14.0, pint 0.26.1); no person has checked this |

## Skills

| Skill | Origin | Use |
|---|---|---|
| uncertainty-and-units | K-Dense (MIT) | units with pint, GUM uncertainty propagation and budgets, plausibility checks |
| statistical-power | K-Dense (MIT) | sample size and power, closed form and by simulation |
| experimental-design | K-Dense (MIT) | test matrices, randomisation, blocking, factorial designs |
| pymc | K-Dense (Apache-2.0) | Bayesian calibration, hierarchical models, MCMC diagnostics |
| statsmodels | K-Dense (BSD-3-Clause) | regression, GLM, mixed models, ARIMA/SARIMAX, diagnostics |
| sympy | K-Dense (BSD-3-Clause) | symbolic derivations, linear algebra, code generation |

Skills written for this collection will be added here, each with its tests.

## Use

- Claude Science: Customize, Skills, Import from GitHub, then this repository.
- Claude Code: copy `skills/<name>/` into `~/.claude/skills/`.

## Rules for contributions

- Every number a skill prints traces to a file and the code that produced it.
- Scripts ship with a known-answer test: recover known parameters from simulated data. Run them with `python -m unittest discover tests`, after `pip install numpy scipy pandas statsmodels pint uncertainties pydoe`.
- No credentials, private data, local paths or project-internal names in this repository.

## Licence

Original skills: MIT (`LICENSE`). Imported skills: the licence named in the `license` field of each `SKILL.md`, listed in `THIRD_PARTY.md`. The `LICENSE.md` in each folder is the MIT licence of the upstream repository.
