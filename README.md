# claude-skills

Agent skills for geotechnical and structural engineering research: digital twins of foundations and structures, digital image correlation, operational modal analysis, state estimation and uncertainty quantification.

Each skill is a folder `skills/<name>/` with a `SKILL.md` (YAML front matter: `name`, `description`) and optional `scripts/`, `references/` and `assets/`.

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
- Scripts ship with a known-answer test: recover known parameters from simulated data.
- No credentials, private data, local paths or project-internal names in this repository.

## Licence

Original skills: MIT (`LICENSE`). Imported skills keep their own licence file; see `THIRD_PARTY.md`.
