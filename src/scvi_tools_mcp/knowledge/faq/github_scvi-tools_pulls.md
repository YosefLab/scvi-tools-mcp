# scverse/scvi-tools GitHub Pull Requests

1530 pull requests (open, closed and merged, bots excluded) from scverse/scvi-tools with activity in the last 3 years, most recently active first. This snapshot accumulates across refreshes; PRs are only removed once they age out of that window.

## #4186: Backport PR #4181 on branch 1.5.x (fix: avoid overwriting rows in `PosteriorPredictiveCheck.differential_expression` summary)
**PR:** #4186 | **Last activity:** 2026-12-30T12:13:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-30 | **Labels:** optional tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4186

Backport PR #4181: fix: avoid overwriting rows in `PosteriorPredictiveCheck.differential_expression` summary

## #4154: fix: marginal_ll draws exactly n_mc_samples; per-cell output for TOTALVI and CYTOVI
**PR:** #4154 | **Last activity:** 2026-12-30T12:02:17Z
**State:** open | **Author:** @olivia3395 | **Comments:** 1 | **Created:** 2026-12-12 | **Labels:** optional tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4154

Three bugs in the module-level `marginal_ll` methods:

- `VAE.marginal_ll` runs `ceil(n_mc_samples / n_mc_samples_per_pass)` passes of `n_mc_samples_per_pass` samples each, but normalizes the log-sum-exp by `log(n_mc_samples)`. When the pass size does not divide `n_mc_samples`, more samples are drawn than counted and the estimate is inflated by `log(n_drawn / n_mc_samples)`, e.g. `+log(12/10) = +0.18` nats per cell for `n_mc_samples=10, n_mc_samples_per_pass=4`. The last pass now draws only the remaining samples.
- `TOTALVAE.marginal_ll(return_mean=False)` raises `UnboundLocalError` (`log_lkl` is only assigned when `return_mean=True`), so `TOTALVI.get_marginal_ll(return_mean=False)` fails. It now returns the per-cell tensor.
- `CytoVAE.marginal_ll` has no `return_mean` argument, but `get_marginal_ll` always passes it, so `CYTOVI.get_marginal_ll` raises `TypeError`. It now accepts `return_mean` and returns the mean or the per-cell tensor like `VAE`.

Tests: `tests/model/test_model_bug_fixes.py` (sample count with a non-dividing pass size; TOTALVI `return_mean=False`) and `tests/external/cytovi/test_cytovi.py` (CYTOVI `get_marginal_ll`).

AI disclosure: Claude Code (Anthropic) found the bug and drafted the fix, the tests and this description; I reviewed the change and ran the tests locally.

**@ori-kron-wis:** @olivia3395 thanks for this PR! The three fixes look correct. I pushed two commits to your branch: a merge of current `main`, and one additional CYTOVI fix (18189365).

**What the extra fix does:** `CytoVAE.marginal_ll` scored the latent samples under a hardcoded standard normal prior, but CYTOVI uses a learned mixture prior by default (`prior_mixture=True`). The issue predates this PR, but was hidden because `get_marginal_ll` raised a `TypeError`. It now uses `generative_outputs["pz"]`, the prior the model is trained with.

**Effect:** on synthetic data with default settings, the old prior overestimated the marginal log-likelihood by about 0.9–1.2 nats per cell on average. I also compared against numerical integration with a 1D latent space and a mixture prior shifted away from N(0, 1): t …

## #4181: fix: avoid overwriting rows in `PosteriorPredictiveCheck.differential_expression` summary
**PR:** #4181 | **Last activity:** 2026-12-30T12:01:33Z
**State:** merged | **Author:** @zaydiscold | **Comments:** 1 | **Created:** 2026-12-29 | **Labels:** optional tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4181

## Summary
In `PosteriorPredictiveCheck.differential_expression()`, the `summary` DataFrame is pre-allocated with `len(groups) * len(models)` rows, but inside the nested `(group, model)` loop each entry was written to `df.loc[i, ...]` using only the outer `group` index `i`.

When comparing 2 or more models, each subsequent model overwrote the earlier models' rows at indices `0 .. len(groups) - 1`, leaving only the last model in `ppc.metrics["diff_exp"]["summary"]` and filling the remaining `(len(models) - 1) * len(groups)` rows with `NaN`.

## Changes
- `src/scvi/criticism/_ppc.py`: Track a sequential `row_idx` across `(group, model)` iterations and assign each summary row to `df.loc[row_idx, ...]`.
- `tests/criticism/test_criticism_fixes.py`: Add `test_ppc_de_summary_multiple_models` verifying that all `(group, model)` pairs are present in `ppc.metrics["diff_exp"]["summary"]` with no overwritten or `NaN` rows.

## Verification
- Verified `test_ppc_de_summary_multiple_models` fails on `main` (`model_a` missing; trailing rows all `NaN`).
- Verified all criticism tests pass after the fix:
  ```bash
  pytest -v tests/criticism/test_criticism_fixes.py tests/criticism/test_criticism_audit_fixes.py tests/criticism/test_criticism.py -k "not test_ppc_init"
  pytest -v --optional tests/criticism/test_criticism.py -k "test_ppc_de"
  ```
- Verified `git diff --check` is clean.

**@ori-kron-wis:** @zaydiscold Thank you, approved.

## #4185: Backport PR #4184 on branch 1.5.x (docs: add scvi-tools ecosystem overview page)
**PR:** #4185 | **Last activity:** 2026-12-29T13:54:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-29 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4185

Backport PR #4184: docs: add scvi-tools ecosystem overview page

## #4184: docs: add scvi-tools ecosystem overview page
**PR:** #4184 | **Last activity:** 2026-12-29T13:44:45Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-29 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4184

## #4183: Backport PR #4182 on branch 1.5.x (ci: require numba>=0.63.0 to avoid incompatible numpy 2.6 pairing. )
**PR:** #4183 | **Last activity:** 2026-12-29T12:17:42Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-29 | **Labels:** autotune, cuda tests, private tests, optional tests, internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4183

Backport PR #4182: ci: require numba>=0.63.0 to avoid incompatible numpy 2.6 pairing.

## #4182: ci: require numba>=0.63.0 to avoid incompatible numpy 2.6 pairing.
**PR:** #4182 | **Last activity:** 2026-12-29T11:38:49Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-29 | **Labels:** autotune, cuda tests, private tests, optional tests, internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4182

Then fix all other packages version

## #4180: Backport PR #4177 on branch 1.5.x (build(deps): bump the actions-deps group with 2 updates)
**PR:** #4180 | **Last activity:** 2026-12-28T13:45:55Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-28 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4180

Backport PR #4177: build(deps): bump the actions-deps group with 2 updates

## #4179: Backport PR #4178 on branch 1.5.x (build(deps): bump the pre-commit group with 3 updates)
**PR:** #4179 | **Last activity:** 2026-12-28T13:40:07Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-28 | **Labels:** dependencies, on-merge: backport to 1.5.x, pre_commit | **URL:** https://github.com/scverse/scvi-tools/pull/4179

Backport PR #4178: build(deps): bump the pre-commit group with 3 updates

## #4176: docs: load MathJax from cdnjs so formulas render again
**PR:** #4176 | **Last activity:** 2026-12-28T08:58:52Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-28 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4176

Formulas in the online docs showed up as raw LaTeX, e.g. \(\rho_n\).
  Sphinx loads MathJax from jsDelivr by default, and jsDelivr can answer
  browsers with a Cloudflare bot check (HTTP 503) instead of the script,
  so MathJax never starts.

  Set mathjax_path to MathJax 3.2.2 on cdnjs. Stay on v3 because v4 still
  references jsDelivr for its fonts, even when the script is hosted
  elsewhere.

## #4175: Backport PR #4173 on branch 1.5.x (fix: validate gene_likelihood and dispersion options across models)
**PR:** #4175 | **Last activity:** 2026-12-27T14:11:49Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-27 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4175

Backport PR #4173: fix: validate gene_likelihood and dispersion options across models

## #4171: fix: handle unsupported gene_likelihood in MULTIVI and SCVI
**PR:** #4171 | **Last activity:** 2026-12-27T14:04:16Z
**State:** closed | **Author:** @Rusheel86 | **Comments:** 1 | **Created:** 2026-12-24 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4171

Closes #4170

- `MULTIVI` and `SCVI` accept `"negative_binomial"` as an alias for `"nb"`.
- Any other unsupported value raises a `ValueError`. Before, `MULTIVI` trained with an expression loss of 0.
- The user guides now say `"nb"`.

The `VAE` error is not raised in `__init__` because scAR and DRVI pass their own likelihood names through it.

`MULTIVI` models already saved with `"negative_binomial"` will load as `"nb"`, but their RNA decoder was never trained, so they need retraining.

AI use: written with Claude Opus 5.6 via Claude Code.

**@ori-kron-wis:** thanks @Rusheel86 , I added this fix in another PR, as this problem seems to be duplicated across many models.

## #4173: fix: validate gene_likelihood and dispersion options across models
**PR:** #4173 | **Last activity:** 2026-12-27T14:03:52Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-12-27 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4173

- SysVI VarEncoder: remove the never-implemented `"linear"` mode from the

    `Literal`.

  Tests: parametrize MULTIVI, TOTALVI, LinearSCVI and AUTOZI over all
  supported dispersion / likelihood / zero-inflation values, and check that
  unsupported `gene-cell` raises and that fixed AutoZI priors are kept.

    Includes scverse/scvi-tools#4171 (closes #4170):
  - MULTIVI and SCVI accept "negative_binomial" as an alias for "nb" and raise a ValueError for unknown gene_likelihood values (MULTIVI used to train silently without the expression loss). User guides now say "nb".

      - TOTALVI/TOTALANVI: any gene_likelihood other than "zinb" (including "poisson" and typos) was silently trained as NB; scAR raised UnboundLocalError for unknown values. Both now accept the "negative_binomial" alias and raise a ValueError otherwise.

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/pull/4171

## #4174: Backport PR #4172 on branch 1.5.x (fix: SCBASSET.get_tf_activity with pandas 3)
**PR:** #4174 | **Last activity:** 2026-12-27T13:34:22Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-27 | **Labels:** optional tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4174

Backport PR #4172: fix: SCBASSET.get_tf_activity with pandas 3

## #4172: fix: SCBASSET.get_tf_activity with pandas 3
**PR:** #4172 | **Last activity:** 2026-12-27T13:23:07Z
**State:** merged | **Author:** @monlex13 | **Comments:** 0 | **Created:** 2026-12-25 | **Labels:** optional tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4172

`SCBASSET.get_tf_activity` stops with pandas 3, because `DataFrame.applymap` was removed:

```
AttributeError: 'DataFrame' object has no attribute 'applymap'
```

pandas was only used here to turn the letters into codes, so I build the tensors directly. That works with any pandas version.

There was no test for this method. The new one runs it on a small motif library in a temporary folder. It fails on `main` and passes with the fix (Python 3.13, pandas 3.1, CPU). `ruff check` and `ruff format --check` pass. I didn't run it with the real motif files.

Claude found the bug, wrote the fix and ran these checks.

## #4168: Backport PR #4167 on branch 1.5.x ( test: speed up the default test run)
**PR:** #4168 | **Last activity:** 2026-12-22T13:13:33Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-22 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4168

Backport PR #4167:  test: speed up the default test run

## #4167: test: speed up the default test run
**PR:** #4167 | **Last activity:** 2026-12-22T13:05:37Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-22 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4167

Per-test timings rebuilt from the CI log showed a large share of the
  ~5-7 min pytest step in a few places: one-time numba JIT compilation
  triggered by the criticism report, the empirical protein background
  prior fitted on every TOTALVI/TOTALANVI construction, and differential
  expression repeated across all gene likelihoods.

  - conftest: add a session fixture that fits the TOTALVI protein background prior on 10 sampled cells instead of 100. No test depends on the fitted values, and the code path stays covered.
  - test_scvi: run the full matrix of differential_expression argument combinations for the zinb likelihood only; the other likelihoods keep one plain and one importance-weighted call.
  - test_scvi_with_external_indices: drop the body copied from test_scvi and assert instead that the train/validation/test indices match the ones passed in.
  - Mark test_prep_scvi_hub_model and test_ppc_de as optional. Together they took about 60s per CI job, nearly all of it first-use JIT of umap, sparse and scanpy.

  create_criticism_report and PPC.differential_expression are now only
  exercised with --optional.

## #2979: Manual merge ruff and version fixes into 1.2
**PR:** #2979 | **Last activity:** 2026-12-21T22:21:34Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 4 | **Created:** 2024-09-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2979

1.2 manual merge with main before release

**@sc6498544-png:** <img width="1481" height="2560" alt="IMG-20261221-WA0009" src="https://github.com/user-attachments/assets/57bd7611-4d88-41e1-86d8-b3b57270a43c" />

**@sc6498544-png:** تلاغثزبمل

**@sc6498544-png:** Fyfste fyeu

**@sc6498544-png:** Mohammad

## #4166: Backport PR #4165 on branch 1.5.x (test: fix macOS CI failures in mlxSCVI save/load and add_dna_sequence tests)
**PR:** #4166 | **Last activity:** 2026-12-21T21:09:45Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-21 | **Labels:** macos tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4166

Backport PR #4165: test: fix macOS CI failures in mlxSCVI save/load and add_dna_sequence tests

## #4165: test: fix macOS CI failures in mlxSCVI save/load and add_dna_sequence tests
**PR:** #4165 | **Last activity:** 2026-12-21T20:54:00Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-21 | **Labels:** macos tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4165

- test_mlx_scvi_save_load: pass prefix="mlx_" to view_setup_args. The test only passed when an earlier test had left an unprefixed model.pt in the session-scoped save_path; #3908 removed the tests that did so.
  - test_add_dna_sequence_matches_per_nucleotide_encoding: stub the whole genomepy module instead of patching genomepy.Genome. Importing the real package fails on the macOS Python 3.14 runner, because its mysql-connector-python<=8.4 dependency uses ssl.PROTOCOL_TLSv1, which is missing there.

## #4164: Backport PR #4163 on branch 1.5.x (build(deps): bump the pre-commit group with 3 updates)
**PR:** #4164 | **Last activity:** 2026-12-21T15:40:41Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-21 | **Labels:** dependencies, on-merge: backport to 1.5.x, pre_commit | **URL:** https://github.com/scverse/scvi-tools/pull/4164

Backport PR #4163: build(deps): bump the pre-commit group with 3 updates

## #4162: Backport PR #4155 on branch 1.5.x (build(deps): bump the actions-deps group with 2 updates)
**PR:** #4162 | **Last activity:** 2026-12-20T17:56:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-20 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4162

Backport PR #4155: build(deps): bump the actions-deps group with 2 updates

## #4161: Backport PR #3908 on branch 1.5.x (Refactor [WIP]: Removed the spatial models from scvi-tools in v1.6 and move them to scVIVA-Tools)
**PR:** #4161 | **Last activity:** 2026-12-20T16:44:55Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-20 | **Labels:** autotune, cuda tests, private tests, optional tests, internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4161

Backport PR #3908: Refactor [WIP]: Removed the spatial models from scvi-tools in v1.6 and move them to scVIVA-Tools

## #3908: Refactor [WIP]: Removed the spatial models from scvi-tools in v1.6 and move them to scVIVA-Tools
**PR:** #3908 | **Last activity:** 2026-12-20T16:27:18Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-09 | **Labels:** autotune, cuda tests, private tests, optional tests, internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3908

inc all peripheral classes/functions that are no longer used

## #3997: build: v1.6.x: drop Python 3.12 support, add Python 3.15 support
**PR:** #3997 | **Last activity:** 2026-12-15T19:34:59Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-09-06 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3997

**@ori-kron-wis:** depend on https://github.com/h5py/h5py/issues/2993

## #4153: Backport PR #4152 on branch 1.5.x (Fix typo in index.md)
**PR:** #4153 | **Last activity:** 2026-12-15T01:55:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-09 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4153

Backport PR #4152: Fix typo in index.md

## #4151: Backport PR #4150 on branch 1.5.x (docs: remove destvi in R link)
**PR:** #4151 | **Last activity:** 2026-12-15T01:55:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-08 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4151

Backport PR #4150: docs: remove destvi in R link

## #4149: Backport PR #4148 on branch 1.5.x (docs: automated update of tutorials)
**PR:** #4149 | **Last activity:** 2026-12-15T01:55:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-08 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4149

Backport PR #4148: docs: automated update of tutorials

## #4146: Backport PR #4144 on branch 1.5.x (build(deps): bump the pre-commit group with 3 updates)
**PR:** #4146 | **Last activity:** 2026-12-15T01:54:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-07 | **Labels:** dependencies, on-merge: backport to 1.5.x, pre_commit | **URL:** https://github.com/scverse/scvi-tools/pull/4146

Backport PR #4144: build(deps): bump the pre-commit group with 3 updates

## #4145: Backport PR #4143 on branch 1.5.x (build(deps): bump aws-actions/configure-aws-credentials from 6.3.0 to 6.3.1 in the actions-deps group)
**PR:** #4145 | **Last activity:** 2026-12-15T01:54:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-07 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4145

Backport PR #4143: build(deps): bump aws-actions/configure-aws-credentials from 6.3.0 to 6.3.1 in the actions-deps group

## #4142: Backport PR #4141 on branch 1.5.x (docs: automated update of tutorials)
**PR:** #4142 | **Last activity:** 2026-12-15T01:54:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-07 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4142

Backport PR #4141: docs: automated update of tutorials

## #4140: Backport PR #4139 on branch 1.5.x ( fix: bug fixes and dead-code cleanup from #4138, without the performance changes)
**PR:** #4140 | **Last activity:** 2026-12-15T01:54:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-07 | **Labels:** autotune, cuda tests, private tests, optional tests, internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4140

Backport PR #4139:  fix: bug fixes and dead-code cleanup from #4138, without the performance changes

## #4147: Backport PR #4138 on branch 1.5.x (perf: v1.6.x: faster, lower-memory training, inference and DE; bug fixes)
**PR:** #4147 | **Last activity:** 2026-12-15T01:54:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-08 | **Labels:** cuda tests, optional tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4147

Backport PR #4138: perf: v1.6.x: faster, lower-memory training, inference and DE; bug fixes

## #4135: Backport PR #4133 on branch 1.5.x (build(deps): bump the pre-commit group with 4 updates)
**PR:** #4135 | **Last activity:** 2026-12-15T01:54:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-01 | **Labels:** dependencies, on-merge: backport to 1.5.x, pre_commit | **URL:** https://github.com/scverse/scvi-tools/pull/4135

Backport PR #4133: build(deps): bump the pre-commit group with 4 updates

## #4134: Backport PR #4132 on branch 1.5.x (build(deps): bump astral-sh/setup-uv from 10.3.3 to 10.4.0 in the actions-deps group)
**PR:** #4134 | **Last activity:** 2026-12-15T01:53:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-01 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4134

Backport PR #4132: build(deps): bump astral-sh/setup-uv from 10.3.3 to 10.4.0 in the actions-deps group

## #4125: Backport PR #4124 on branch 1.5.x (  fix(vivs): get_hier_importance works without fastcluster)
**PR:** #4125 | **Last activity:** 2026-12-15T01:53:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-26 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4125

Backport PR #4124:   fix(vivs): get_hier_importance works without fastcluster

## #4123: Backport PR #4122 on branch 1.5.x (  fix(hub): load scvi.external models from the hub)
**PR:** #4123 | **Last activity:** 2026-12-15T01:53:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-26 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4123

Backport PR #4122:   fix(hub): load scvi.external models from the hub

## #4118: Backport PR #4117 on branch 1.5.x (build(deps): bump the pre-commit group with 2 updates)
**PR:** #4118 | **Last activity:** 2026-12-15T01:53:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-23 | **Labels:** dependencies, on-merge: backport to 1.5.x, pre_commit | **URL:** https://github.com/scverse/scvi-tools/pull/4118

Backport PR #4117: build(deps): bump the pre-commit group with 2 updates

## #4119: Backport PR #4116 on branch 1.5.x (build(deps): bump peter-evans/create-pull-request from 8.1.2 to 8.1.3 in the actions-deps group)
**PR:** #4119 | **Last activity:** 2026-12-15T01:53:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-23 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4119

Backport PR #4116: build(deps): bump peter-evans/create-pull-request from 8.1.2 to 8.1.3 in the actions-deps group

## #4120: Backport PR #4115 on branch 1.5.x (Adding quantile-based minmax scaling to cytovi.scale)
**PR:** #4120 | **Last activity:** 2026-12-15T01:53:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2026-11-23 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4120

Backport PR #4115: Adding quantile-based minmax scaling to cytovi.scale

**@florianingelfinger:** Thanks @ori-kron-wis and @NavidadK!

## #4114: Backport PR #4113 on branch 1.5.x (docs: add citing section and missing core references)
**PR:** #4114 | **Last activity:** 2026-12-15T01:52:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-17 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4114

Backport PR #4113: docs: add citing section and missing core references

## #4111: Backport PR #4110 on branch 1.5.x (build(deps): bump peter-evans/create-pull-request from 8.1.1 to 8.1.2 in the actions-deps group)
**PR:** #4111 | **Last activity:** 2026-12-15T01:52:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-16 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4111

Backport PR #4110: build(deps): bump peter-evans/create-pull-request from 8.1.1 to 8.1.2 in the actions-deps group

## #4112: Backport PR #4109 on branch 1.5.x (build(deps): bump https://github.com/biomejs/pre-commit from v2.6.5 to 2.6.6 in the pre-commit group)
**PR:** #4112 | **Last activity:** 2026-12-15T01:52:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-16 | **Labels:** dependencies, on-merge: backport to 1.5.x, pre_commit | **URL:** https://github.com/scverse/scvi-tools/pull/4112

Backport PR #4109: build(deps): bump https://github.com/biomejs/pre-commit from v2.6.5 to 2.6.6 in the pre-commit group

## #4107: Backport PR #4104 on branch 1.5.x (build(deps): bump docker/login-action from 4.7.0 to 4.8.0 in the actions-deps group)
**PR:** #4107 | **Last activity:** 2026-12-15T01:52:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-15 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4107

Backport PR #4104: build(deps): bump docker/login-action from 4.7.0 to 4.8.0 in the actions-deps group

## #4106: Backport PR #4103 on branch 1.5.x (build(deps): bump https://github.com/biomejs/pre-commit from v2.6.4 to 2.6.5 in the pre-commit group across 1 directory)
**PR:** #4106 | **Last activity:** 2026-12-15T01:52:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-15 | **Labels:** dependencies, on-merge: backport to 1.5.x, pre_commit | **URL:** https://github.com/scverse/scvi-tools/pull/4106

Backport PR #4103: build(deps): bump https://github.com/biomejs/pre-commit from v2.6.4 to 2.6.5 in the pre-commit group across 1 directory

## #4100: Backport PR #4099 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #4100 | **Last activity:** 2026-12-15T01:52:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-10 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4100

Backport PR #4099: [pre-commit.ci] pre-commit autoupdate

## #4098: Backport PR #4097 on branch 1.5.x (build(deps): bump astral-sh/setup-uv from 10.3.2 to 10.3.3 in the actions-deps group)
**PR:** #4098 | **Last activity:** 2026-12-15T01:51:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-09 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4098

Backport PR #4097: build(deps): bump astral-sh/setup-uv from 10.3.2 to 10.3.3 in the actions-deps group

## #4096: Backport PR #4095 on branch 1.5.x (docs: adapt to new scverse-doc feature)
**PR:** #4096 | **Last activity:** 2026-12-15T01:51:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-05 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4096

Backport PR #4095: docs: adapt to new scverse-doc feature

## #4093: Backport PR #4092 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #4093 | **Last activity:** 2026-12-15T01:51:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-03 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4093

Backport PR #4092: [pre-commit.ci] pre-commit autoupdate

## #4094: Backport PR #4091 on branch 1.5.x (docs: move to scverse-doc and adopt the shared scverse docs TOC)
**PR:** #4094 | **Last activity:** 2026-12-15T01:51:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-03 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4094

Backport PR #4091: docs: move to scverse-doc and adopt the shared scverse docs TOC

## #4090: Backport PR #4089 on branch 1.5.x (build(deps): bump the actions-deps group with 3 updates)
**PR:** #4090 | **Last activity:** 2026-12-15T01:51:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-02 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4090

Backport PR #4089: build(deps): bump the actions-deps group with 3 updates

## #4088: Backport PR #4087 on branch 1.5.x (fix(distributions): stabilize float32 NB gradient with respect to mu)
**PR:** #4088 | **Last activity:** 2026-12-15T01:51:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-01 | **Labels:** autotune, cuda tests, optional tests, windows tests, macos tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4088

Backport PR #4087: fix(distributions): stabilize float32 NB gradient with respect to mu

## #4085: Backport PR #4084 on branch 1.5.x (docs: automated update of tutorials)
**PR:** #4085 | **Last activity:** 2026-12-15T01:50:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-28 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4085

Backport PR #4084: docs: automated update of tutorials

## #4083: Backport PR #4082 on branch 1.5.x (release: v1.5.2)
**PR:** #4083 | **Last activity:** 2026-12-15T01:50:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-28 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4083

Backport PR #4082: release: v1.5.2

## #4081: Backport PR #4080 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #4081 | **Last activity:** 2026-12-15T01:50:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-28 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4081

Backport PR #4080: [pre-commit.ci] pre-commit autoupdate

## #4078: Backport PR #4077 on branch 1.5.x (docs: point spatial and DiagVI tutorial links to scVIVA-Tools)
**PR:** #4078 | **Last activity:** 2026-12-15T01:50:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-25 | **Labels:** internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4078

Backport PR #4077: docs: point spatial and DiagVI tutorial links to scVIVA-Tools

## #4076: Backport PR #4075 on branch 1.5.x (fix(scbasset): compute training AUROC on CPU when the model is on MPS)
**PR:** #4076 | **Last activity:** 2026-12-15T01:50:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-25 | **Labels:** macos tests, mps, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4076

Backport PR #4075: fix(scbasset): compute training AUROC on CPU when the model is on MPS

## #4067: Backport PR #4066 on branch 1.5.x (fix(scanvi): register from_scvi_model datamodule registry as SCANVI so the model can be reloaded)
**PR:** #4067 | **Last activity:** 2026-12-15T01:50:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-22 | **Labels:** custom_dataloader, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4067

Backport PR #4066: fix(scanvi): register from_scvi_model datamodule registry as SCANVI so the model can be reloaded

## #4061: Backport PR #4060 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #4061 | **Last activity:** 2026-12-15T01:49:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-20 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4061

Backport PR #4060: [pre-commit.ci] pre-commit autoupdate

## #4062: Backport PR #4058 on branch 1.5.x (fix(data): pair pbmc_dataset counts with the right cell on barcode collision)
**PR:** #4062 | **Last activity:** 2026-12-15T01:49:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-20 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4062

Backport PR #4058: fix(data): pair pbmc_dataset counts with the right cell on barcode collision

## #4056: Backport PR #4054 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #4056 | **Last activity:** 2026-12-15T01:49:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-14 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4056

Backport PR #4054: [pre-commit.ci] pre-commit autoupdate

## #4065: Backport PR #4051 on branch 1.5.x ( fix: SCANVI registry, NB mixture sampling/theta2, MULTIVI protein covariates)
**PR:** #4065 | **Last activity:** 2026-12-15T01:49:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-21 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4065

Backport PR #4051:  fix: SCANVI registry, NB mixture sampling/theta2, MULTIVI protein covariates

## #4050: Backport PR #4049 on branch 1.5.x (perf: remove per-minibatch overhead in data loading and inference)
**PR:** #4050 | **Last activity:** 2026-12-15T01:49:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-07 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4050

Backport PR #4049: perf: remove per-minibatch overhead in data loading and inference

## #4053: Backport PR #4048 on branch 1.5.x (fix(cytovi): DE test mode, DA stability/alignment, posterior scale, supplied AnnData)
**PR:** #4053 | **Last activity:** 2026-12-15T01:49:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-11 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4053

Backport PR #4048: fix(cytovi): DE test mode, DA stability/alignment, posterior scale, supplied AnnData

## #4047: Backport PR #4046 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #4047 | **Last activity:** 2026-12-15T01:48:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-06 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4047

Backport PR #4046: [pre-commit.ci] pre-commit autoupdate

## #4043: Backport PR #4042 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #4043 | **Last activity:** 2026-12-15T01:48:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-04 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4043

Backport PR #4042: [pre-commit.ci] pre-commit autoupdate

## #4039: Backport PR #4038 on branch 1.5.x (fix: support for annbatch 0.3)
**PR:** #4039 | **Last activity:** 2026-12-15T01:48:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-24 | **Labels:** cuda tests, custom_dataloader, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4039

Backport PR #4038: fix: support for annbatch 0.3

## #4121: Backport PR #4033 on branch 1.5.x (fix(totalvi): apply protein capture efficiency in posterior predictive samples)
**PR:** #4121 | **Last activity:** 2026-12-15T01:48:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-11-23 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4121

Backport PR #4033: fix(totalvi): apply protein capture efficiency in posterior predictive samples

## #4032: Backport PR #4030 on branch 1.5.x (build(deps): bump the actions-deps group with 2 updates)
**PR:** #4032 | **Last activity:** 2026-12-15T01:48:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-23 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4032

Backport PR #4030: build(deps): bump the actions-deps group with 2 updates

## #4031: Backport PR #4021 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #4031 | **Last activity:** 2026-12-15T01:48:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-23 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4031

Backport PR #4021: [pre-commit.ci] pre-commit autoupdate

## #4045: Backport PR #4020 on branch 1.5.x (feat: Extract some methods of DRVI for easier extention + code improvement)
**PR:** #4045 | **Last activity:** 2026-12-15T01:47:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-05 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4045

Backport PR #4020: feat: Extract some methods of DRVI for easier extention + code improvement

## #4044: Backport PR #4019 on branch 1.5.x (feat: FCLayers residual and forward kwargs)
**PR:** #4044 | **Last activity:** 2026-12-15T01:47:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-10-05 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4044

Backport PR #4019: feat: FCLayers residual and forward kwargs

## #4016: Backport PR #4015 on branch 1.5.x (docs: automated update of tutorials)
**PR:** #4016 | **Last activity:** 2026-12-15T01:47:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-10 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4016

Backport PR #4015: docs: automated update of tutorials

## #4013: Backport PR #4012 on branch 1.5.x (fix(cytovi): fix subsample() groupby crash on pandas>=3.0)
**PR:** #4013 | **Last activity:** 2026-12-15T01:47:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-10 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4013

Backport PR #4012: fix(cytovi): fix subsample() groupby crash on pandas>=3.0

## #4010: Backport PR #4009 on branch 1.5.x (docs: automated update of tutorials)
**PR:** #4010 | **Last activity:** 2026-12-15T01:47:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-09 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4010

Backport PR #4009: docs: automated update of tutorials

## #4008: Backport PR #4007 on branch 1.5.x (fix(cytovi): avoid nan loss with beta likelihood on merged overlapping panels)
**PR:** #4008 | **Last activity:** 2026-12-15T01:47:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-09 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4008

Backport PR #4007: fix(cytovi): avoid nan loss with beta likelihood on merged overlapping panels

## #4005: Backport PR #4004 on branch 1.5.x (ci(windows): enable MSVC cl.exe so torch.compile tests can run)
**PR:** #4005 | **Last activity:** 2026-12-15T01:46:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-08 | **Labels:** windows tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4005

Backport PR #4004: ci(windows): enable MSVC cl.exe so torch.compile tests can run

## #4003: Backport PR #4002 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #4003 | **Last activity:** 2026-12-15T01:46:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-08 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4003

Backport PR #4002: [pre-commit.ci] pre-commit autoupdate

## #4001: Backport PR #4000 on branch 1.5.x (build(deps): bump aws-actions/configure-aws-credentials from 6.2.3 to 6.2.4 in the actions-deps group)
**PR:** #4001 | **Last activity:** 2026-12-15T01:46:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-07 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/4001

Backport PR #4000: build(deps): bump aws-actions/configure-aws-credentials from 6.2.3 to 6.2.4 in the actions-deps group

## #3996: Backport PR #3995 on branch 1.5.x (fix(model): resolve BaseModelClass.view_registry  AttributeError and align _registry/registry access)
**PR:** #3996 | **Last activity:** 2026-12-15T01:46:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-06 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3996

Backport PR #3995: fix(model): resolve BaseModelClass.view_registry  AttributeError and align _registry/registry access

## #3994: Backport PR #3993 on branch 1.5.x (fix(data): handle nullable-string-array var index encoding when reading h5ad for annbatch)
**PR:** #3994 | **Last activity:** 2026-12-15T01:46:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-06 | **Labels:** cuda tests, custom_dataloader, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3994

Backport PR #3993: fix(data): handle nullable-string-array var index encoding when reading h5ad for annbatch

## #3990: Backport PR #3989 on branch 1.5.x (Fix: MPS crash in multiVI)
**PR:** #3990 | **Last activity:** 2026-12-15T01:46:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-03 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3990

Backport PR #3989: Fix: MPS crash in multiVI

## #3988: Backport PR #3987 on branch 1.5.x (fix(data): retry transient connection errors when downloading built-in datasets)
**PR:** #3988 | **Last activity:** 2026-12-15T01:45:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-02 | **Labels:** internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3988

Backport PR #3987: fix(data): retry transient connection errors when downloading built-in datasets

## #3986: Backport PR #3985 on branch 1.5.x ( fix(data): drop duplicated cd4_t_helper batch in purified_pbmc_dataset)
**PR:** #3986 | **Last activity:** 2026-12-15T01:45:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-02 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3986

Backport PR #3985:  fix(data): drop duplicated cd4_t_helper batch in purified_pbmc_dataset

## #3983: Backport PR #3982 on branch 1.5.x (build(deps): bump re-actors/alls-green from 1.2.2 to 1.3.0 in the actions-deps group)
**PR:** #3983 | **Last activity:** 2026-12-15T01:45:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-02 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/3983

Backport PR #3982: build(deps): bump re-actors/alls-green from 1.2.2 to 1.3.0 in the actions-deps group

## #3999: Backport PR #3981 on branch 1.5.x (Take the MPS CPU detour only when the torch build needs it)
**PR:** #3999 | **Last activity:** 2026-12-15T01:45:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-07 | **Labels:** cuda tests, optional tests, macos tests, mps, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3999

Backport PR #3981: Take the MPS CPU detour only when the torch build needs it

## #3979: Backport PR #3978 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3979 | **Last activity:** 2026-12-15T01:45:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-01 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3979

Backport PR #3978: [pre-commit.ci] pre-commit autoupdate

## #3975: Backport PR #3974 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3975 | **Last activity:** 2026-12-15T01:45:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-08-25 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3975

Backport PR #3974: [pre-commit.ci] pre-commit autoupdate

## #3976: Backport PR #3973 on branch 1.5.x (build(deps): bump the actions-deps group with 2 updates)
**PR:** #3976 | **Last activity:** 2026-12-15T01:44:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-08-25 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/3976

Backport PR #3973: build(deps): bump the actions-deps group with 2 updates

## #3972: Backport PR #3971 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3972 | **Last activity:** 2026-12-15T01:44:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-08-18 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3972

Backport PR #3971: [pre-commit.ci] pre-commit autoupdate

## #3969: Backport PR #3968 on branch 1.5.x (docs: Adding link to pertpy's scgen)
**PR:** #3969 | **Last activity:** 2026-12-15T01:44:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-08-16 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3969

Backport PR #3968: docs: Adding link to pertpy's scgen

## #3966: Backport PR #3965 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3966 | **Last activity:** 2026-12-15T01:44:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-08-11 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3966

Backport PR #3965: [pre-commit.ci] pre-commit autoupdate

## #3964: Backport PR #3963 on branch 1.5.x (build(deps): bump the actions-deps group with 3 updates)
**PR:** #3964 | **Last activity:** 2026-12-15T01:44:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-08-10 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/3964

Backport PR #3963: build(deps): bump the actions-deps group with 3 updates

## #3970: Backport PR #3962 on branch 1.5.x (fix: crash extending batch categories with missing values at query time)
**PR:** #3970 | **Last activity:** 2026-12-15T01:44:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-08-17 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3970

Backport PR #3962: fix: crash extending batch categories with missing values at query time

## #3959: Backport PR #3958 on branch 1.5.x (fix: methylvi mudata updates)
**PR:** #3959 | **Last activity:** 2026-12-15T01:43:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-08-04 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3959

Backport PR #3958: fix: methylvi mudata updates

## #3957: Backport PR #3956 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3957 | **Last activity:** 2026-12-15T01:43:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-08-04 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3957

Backport PR #3956: [pre-commit.ci] pre-commit autoupdate

## #3961: Backport PR #3955 on branch 1.5.x (build(deps): bump the actions-deps group with 2 updates)
**PR:** #3961 | **Last activity:** 2026-12-15T01:43:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-08-05 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/3961

Backport PR #3955: build(deps): bump the actions-deps group with 2 updates

## #4011: Backport PR #3954 on branch 1.5.x (Feat: VIVS: conditional-randomization-test model for gene-level variable selection against niche composition or other obsm responses)
**PR:** #4011 | **Last activity:** 2026-12-15T01:43:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-09-09 | **Labels:** cuda tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4011

Backport PR #3954: Feat: VIVS: conditional-randomization-test model for gene-level variable selection against niche composition or other obsm responses

## #3953: Backport PR #3952 on branch 1.5.x (fix: defer requests import in scvi.hub._url to point of use)
**PR:** #3953 | **Last activity:** 2026-12-15T01:43:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-29 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3953

Backport PR #3952: fix: defer requests import in scvi.hub._url to point of use

## #3951: Backport PR #3950 on branch 1.5.x (fix: defer huggingface_hub import in scvi.hub to point of use)
**PR:** #3951 | **Last activity:** 2026-12-15T01:43:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-29 | **Labels:** hub, private tests, internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3951

Backport PR #3950: fix: defer huggingface_hub import in scvi.hub to point of use

## #3945: Backport PR #3944 on branch 1.5.x (fix: GitHub withholds repo Actions secrets (CODECOV_TOKEN) from workow runs triggered by dependabot[bot])
**PR:** #3945 | **Last activity:** 2026-12-15T01:42:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-28 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3945

Backport PR #3944: fix: GitHub withholds repo Actions secrets (CODECOV_TOKEN) from workow runs triggered by dependabot[bot]

## #3946: Backport PR #3943 on branch 1.5.x (build(deps): bump the actions-deps group with 3 updates)
**PR:** #3946 | **Last activity:** 2026-12-15T01:42:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-28 | **Labels:** dependencies, on-merge: backport to 1.5.x, github_actions | **URL:** https://github.com/scverse/scvi-tools/pull/3946

Backport PR #3943: build(deps): bump the actions-deps group with 3 updates

## #3941: Backport PR #3940 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3941 | **Last activity:** 2026-12-15T01:42:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-27 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3941

Backport PR #3940: [pre-commit.ci] pre-commit autoupdate

## #3939: Backport PR #3938 on branch 1.5.x (docs: automated update of tutorials)
**PR:** #3939 | **Last activity:** 2026-12-15T01:42:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-26 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3939

Backport PR #3938: docs: automated update of tutorials

## #3936: Backport PR #3935 on branch 1.5.x (docs: Update docs with recent changes and RAPIDS comments)
**PR:** #3936 | **Last activity:** 2026-12-15T01:42:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-22 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3936

Backport PR #3935: docs: Update docs with recent changes and RAPIDS comments

## #3934: Backport PR #3933 on branch 1.5.x (fix: emit warnings that were silently discarded)
**PR:** #3934 | **Last activity:** 2026-12-15T01:42:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-22 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3934

Backport PR #3933: fix: emit warnings that were silently discarded

## #3932: Backport PR #3931 on branch 1.5.x (docs: Update changlog)
**PR:** #3932 | **Last activity:** 2026-12-15T01:41:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-21 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3932

Backport PR #3931: docs: Update changlog

## #3930: Backport PR #3928 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3930 | **Last activity:** 2026-12-15T01:41:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-21 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3930

Backport PR #3928: [pre-commit.ci] pre-commit autoupdate

## #3929: Backport PR #3927 on branch 1.5.x (fix: saving mudata with ray autotune)
**PR:** #3929 | **Last activity:** 2026-12-15T01:41:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-21 | **Labels:** autotune, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3929

Backport PR #3927: fix: saving mudata with ray autotune

## #3926: Backport PR #3925 on branch 1.5.x (docs: update to RTD)
**PR:** #3926 | **Last activity:** 2026-12-15T01:41:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-20 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3926

Backport PR #3925: docs: update to RTD

## #3924: Backport PR #3923 on branch 1.5.x (docs: taking care of docstring for methylvi and other RTD errors fixes)
**PR:** #3924 | **Last activity:** 2026-12-15T01:41:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-20 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3924

Backport PR #3923: docs: taking care of docstring for methylvi and other RTD errors fixes

## #3922: Backport PR #3921 on branch 1.5.x (docs: render de_silent docstring placeholder in model methods)
**PR:** #3922 | **Last activity:** 2026-12-15T01:41:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-20 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3922

Backport PR #3921: docs: render de_silent docstring placeholder in model methods

## #3919: Backport PR #3918 on branch 1.5.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3919 | **Last activity:** 2026-12-15T01:40:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-14 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3919

Backport PR #3918: [pre-commit.ci] pre-commit autoupdate

## #3917: Backport PR #3916 on branch 1.5.x (ci: update github workflows)
**PR:** #3917 | **Last activity:** 2026-12-15T01:40:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-12 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3917

Backport PR #3916: ci: update github workflows

## #3915: Backport PR #3914 on branch 1.5.x (docs: Adding moving messages for diagvi)
**PR:** #3915 | **Last activity:** 2026-12-15T01:40:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-12 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3915

Backport PR #3914: docs: Adding moving messages for diagvi

## #3913: Backport PR #3912 on branch 1.5.x (docs: automated update of tutorials)
**PR:** #3913 | **Last activity:** 2026-12-15T01:40:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-09 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3913

Backport PR #3912: docs: automated update of tutorials

## #3911: Backport PR #3910 on branch 1.5.x (fix: Removed stacked-linear-from-DRVI)
**PR:** #3911 | **Last activity:** 2026-12-15T01:40:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-09 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3911

Backport PR #3910: fix: Removed stacked-linear-from-DRVI

## #3907: Backport PR #3906 on branch 1.5.x (docs: automated update of tutorials)
**PR:** #3907 | **Last activity:** 2026-12-15T01:40:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-09 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3907

Backport PR #3906: docs: automated update of tutorials

## #3905: Backport PR #3904 on branch 1.5.x (fix: remove local_mode from autotune)
**PR:** #3905 | **Last activity:** 2026-12-15T01:39:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-08 | **Labels:** autotune, internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3905

Backport PR #3904: fix: remove local_mode from autotune

## #3902: Backport PR #3901 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3902 | **Last activity:** 2026-12-15T01:39:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-07 | **URL:** https://github.com/scverse/scvi-tools/pull/3902

Backport PR #3901: docs: automated update of tutorials

## #3900: Backport PR #3899 on branch 1.4.x (fix: annbatch memory test)
**PR:** #3900 | **Last activity:** 2026-12-15T01:39:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-05 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3900

Backport PR #3899: fix: annbatch memory test

## #3896: Backport PR #3895 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3896 | **Last activity:** 2026-12-15T01:39:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/3896

Backport PR #3895: [pre-commit.ci] pre-commit autoupdate

## #3894: Backport PR #3893 on branch 1.4.x (docs: adding docs messages for spatial models  migration to scviva-tools)
**PR:** #3894 | **Last activity:** 2026-12-15T01:39:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-29 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3894

Backport PR #3893: docs: adding docs messages for spatial models  migration to scviva-tools

## #3891: Backport PR #3890 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3891 | **Last activity:** 2026-12-15T01:39:05Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-28 | **URL:** https://github.com/scverse/scvi-tools/pull/3891

Backport PR #3890: docs: automated update of tutorials

## #3888: Backport PR #3887 on branch 1.4.x (fix(resolvi): reduce peak memory during RESOLVI.load())
**PR:** #3888 | **Last activity:** 2026-12-15T01:38:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-28 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3888

Backport PR #3887: fix(resolvi): reduce peak memory during RESOLVI.load()

## #3889: Backport PR #3885 on branch 1.4.x (docs: updated docs of models with ref links)
**PR:** #3889 | **Last activity:** 2026-12-15T01:38:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-28 | **URL:** https://github.com/scverse/scvi-tools/pull/3889

Backport PR #3885: docs: updated docs of models with ref links

## #3892: Backport PR #3883 on branch 1.4.x (feat: Add JointEmbeddingSCVI model)
**PR:** #3892 | **Last activity:** 2026-12-15T01:38:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-29 | **URL:** https://github.com/scverse/scvi-tools/pull/3892

Backport PR #3883: feat: Add JointEmbeddingSCVI model

## #3882: Backport PR #3881 on branch 1.4.x (fix: support validation set in DestVI training and raise clear errors for unsupported validation in RESOLVI)
**PR:** #3882 | **Last activity:** 2026-12-15T01:38:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-24 | **URL:** https://github.com/scverse/scvi-tools/pull/3882

Backport PR #3881: fix: support validation set in DestVI training and raise clear errors for unsupported validation in RESOLVI

## #3898: Backport PR #3880 on branch 1.4.x (Fix: Extract some methods from FCLayers for easier inheritance)
**PR:** #3898 | **Last activity:** 2026-12-15T01:38:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-30 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3898

Backport PR #3880: Fix: Extract some methods from FCLayers for easier inheritance

## #3897: Backport PR #3879 on branch 1.4.x (Fix: scArches query mapping for models using a batch embedding)
**PR:** #3897 | **Last activity:** 2026-12-15T01:38:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-30 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3897

Backport PR #3879: Fix: scArches query mapping for models using a batch embedding

## #3878: Backport PR #3877 on branch 1.4.x (docs: gimvi)
**PR:** #3878 | **Last activity:** 2026-12-15T01:37:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3878

Backport PR #3877: docs: gimvi

## #3876: Backport PR #3875 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3876 | **Last activity:** 2026-12-15T01:37:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3876

Backport PR #3875: [pre-commit.ci] pre-commit autoupdate

## #3874: Backport PR #3873 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3874 | **Last activity:** 2026-12-15T01:37:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3874

Backport PR #3873: docs: automated update of tutorials

## #3872: Backport PR #3871 on branch 1.4.x (docs: add within-cluster differential expression example)
**PR:** #3872 | **Last activity:** 2026-12-15T01:37:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3872

Backport PR #3871: docs: add within-cluster differential expression example

## #3869: Backport PR #3868 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3869 | **Last activity:** 2026-12-15T01:37:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-21 | **URL:** https://github.com/scverse/scvi-tools/pull/3869

Backport PR #3868: docs: automated update of tutorials

## #3870: Backport PR #3867 on branch 1.4.x (fix: mrvi sqrtm_batch to handle new scipy version)
**PR:** #3870 | **Last activity:** 2026-12-15T01:37:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-22 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3870

Backport PR #3867: fix: mrvi sqrtm_batch to handle new scipy version

## #3903: Backport PR #3866 on branch 1.4.x (Add DRVI)
**PR:** #3903 | **Last activity:** 2026-12-15T01:36:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-07 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3903

Backport PR #3866: Add DRVI

## #3864: Backport PR #3863 on branch 1.4.x (fix: torchmrvi annbatch test)
**PR:** #3864 | **Last activity:** 2026-12-15T01:36:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-18 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3864

Backport PR #3863: fix: torchmrvi annbatch test

## #3862: Backport PR #3860 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3862 | **Last activity:** 2026-12-15T01:36:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3862

Backport PR #3860: docs: automated update of tutorials

## #3858: Backport PR #3857 on branch 1.4.x (fix: anndata0.14 integration mudata saving bug)
**PR:** #3858 | **Last activity:** 2026-12-15T01:36:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3858

Backport PR #3857: fix: anndata0.14 integration mudata saving bug

## #3851: Backport PR #3850 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3851 | **Last activity:** 2026-12-15T01:36:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-17 | **URL:** https://github.com/scverse/scvi-tools/pull/3851

Backport PR #3850: docs: automated update of tutorials

## #3849: Backport PR #3848 on branch 1.4.x (fix mcp repolink)
**PR:** #3849 | **Last activity:** 2026-12-15T01:36:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-16 | **URL:** https://github.com/scverse/scvi-tools/pull/3849

Backport PR #3848: fix mcp repolink

## #3847: Backport PR #3844 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3847 | **Last activity:** 2026-12-15T01:35:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-16 | **URL:** https://github.com/scverse/scvi-tools/pull/3847

Backport PR #3844: [pre-commit.ci] pre-commit autoupdate

## #3842: Backport PR #3841 on branch 1.4.x (fix:  conftest file changes to work with new pytest)
**PR:** #3842 | **Last activity:** 2026-12-15T01:35:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3842

Backport PR #3841: fix:  conftest file changes to work with new pytest

## #3837: Backport PR #3836 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3837 | **Last activity:** 2026-12-15T01:35:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3837

Backport PR #3836: [pre-commit.ci] pre-commit autoupdate

## #3838: Backport PR #3835 on branch 1.4.x (ci: bump codecov-action to v6 and fail CI on upload error)
**PR:** #3838 | **Last activity:** 2026-12-15T01:35:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3838

Backport PR #3835: ci: bump codecov-action to v6 and fail CI on upload error

## #3832: Backport PR #3831 on branch 1.4.x (fix: scviva differential duplicates genes)
**PR:** #3832 | **Last activity:** 2026-12-15T01:35:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-03 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3832

Backport PR #3831: fix: scviva differential duplicates genes

## #3861: Backport PR #3830 on branch 1.4.x (refactor(external): share cyclic loader for GIMVI and DIAGVI)
**PR:** #3861 | **Last activity:** 2026-12-15T01:35:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3861

Backport PR #3830: refactor(external): share cyclic loader for GIMVI and DIAGVI

## #3829: Backport PR #3828 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3829 | **Last activity:** 2026-12-15T01:34:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3829

Backport PR #3828: [pre-commit.ci] pre-commit autoupdate

## #3826: Backport PR #3825 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3826 | **Last activity:** 2026-12-15T01:34:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-05-25 | **URL:** https://github.com/scverse/scvi-tools/pull/3826

Backport PR #3825: [pre-commit.ci] pre-commit autoupdate

## #3853: Backport PR #3821 on branch 1.4.x (feat: add rapids singlecell support for cytovi)
**PR:** #3853 | **Last activity:** 2026-12-15T01:34:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-17 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3853

Backport PR #3821: feat: add rapids singlecell support for cytovi

## #3820: Backport PR #3818 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3820 | **Last activity:** 2026-12-15T01:34:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-05-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3820

Backport PR #3818: [pre-commit.ci] pre-commit autoupdate

## #3817: Backport PR #3816 on branch 1.4.x (Fix: list of metrics to be recorded in autotune as well as removal of MLX from CUDA installation)
**PR:** #3817 | **Last activity:** 2026-12-15T01:34:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-05-17 | **Labels:** autotune, macos tests | **URL:** https://github.com/scverse/scvi-tools/pull/3817

Backport PR #3816: Fix: list of metrics to be recorded in autotune as well as removal of MLX from CUDA installation

## #3812: Backport PR #3811 on branch 1.4.x (feat: support for rapids singlecell in scvi-tools)
**PR:** #3812 | **Last activity:** 2026-12-15T01:34:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-05-13 | **URL:** https://github.com/scverse/scvi-tools/pull/3812

Backport PR #3811: feat: support for rapids singlecell in scvi-tools

## #3809: Backport PR #3805 on branch 1.4.x (Fix: grouped-label classification when use_labels_groups=True need to use logits =false.)
**PR:** #3809 | **Last activity:** 2026-12-15T01:33:55Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-05-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3809

Backport PR #3805: Fix: grouped-label classification when use_labels_groups=True need to use logits =false.

## #3808: Backport PR #3803 on branch 1.4.x (fix: updates for mudata, scarches tests for anndata 13)
**PR:** #3808 | **Last activity:** 2026-12-15T01:33:45Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-05-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3808

Backport PR #3803: fix: updates for mudata, scarches tests for anndata 13

## #3807: Backport PR #3797 on branch 1.4.x (feat: Add mudata support for TOTALANVI)
**PR:** #3807 | **Last activity:** 2026-12-15T01:33:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-05-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3807

Backport PR #3797: feat: Add mudata support for TOTALANVI

## #3796: Backport PR #3795 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3796 | **Last activity:** 2026-12-15T01:33:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-29 | **URL:** https://github.com/scverse/scvi-tools/pull/3796

Backport PR #3795: docs: automated update of tutorials

## #3794: Backport PR #3793 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3794 | **Last activity:** 2026-12-15T01:33:15Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-28 | **URL:** https://github.com/scverse/scvi-tools/pull/3794

Backport PR #3793: [pre-commit.ci] pre-commit autoupdate

## #3813: Backport PR #3789 on branch 1.4.x (fix: differential abundance and aggregated posterior computations)
**PR:** #3813 | **Last activity:** 2026-12-15T01:33:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-05-13 | **URL:** https://github.com/scverse/scvi-tools/pull/3813

Backport PR #3789: fix: differential abundance and aggregated posterior computations

## #3790: Backport PR #3788 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3790 | **Last activity:** 2026-12-15T01:32:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3790

Backport PR #3788: [pre-commit.ci] pre-commit autoupdate

## #3859: Backport PR #3786 on branch 1.4.x (refactor: Dropping Jax from scvi-tools)
**PR:** #3859 | **Last activity:** 2026-12-15T01:32:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-18 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3859

Backport PR #3786: refactor: Dropping Jax from scvi-tools

## #3787: Backport PR #3783 on branch 1.4.x (fix: adding sysvi DE option and test.)
**PR:** #3787 | **Last activity:** 2026-12-15T01:32:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-19 | **Labels:** autotune | **URL:** https://github.com/scverse/scvi-tools/pull/3787

Backport PR #3783: fix: adding sysvi DE option and test.

## #3781: Backport PR #3780 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3781 | **Last activity:** 2026-12-15T01:32:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3781

Backport PR #3780: [pre-commit.ci] pre-commit autoupdate

## #3791: Backport PR #3778 on branch 1.4.x (refactor: Warning messages for scviva tools spatial models in scvi-tools)
**PR:** #3791 | **Last activity:** 2026-12-15T01:32:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3791

Backport PR #3778: refactor: Warning messages for scviva tools spatial models in scvi-tools

## #3777: Backport PR #3776 on branch 1.4.x (fix: AttributeError after rich upgrade and MultiVI errors after Mudata upgrade)
**PR:** #3777 | **Last activity:** 2026-12-15T01:32:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3777

Backport PR #3776: fix: AttributeError after rich upgrade and MultiVI errors after Mudata upgrade

## #3771: Backport PR #3768 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3771 | **Last activity:** 2026-12-15T01:31:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3771

Backport PR #3768: [pre-commit.ci] pre-commit autoupdate

## #3767: Backport PR #3766 on branch 1.4.x (docs: updated for mlx)
**PR:** #3767 | **Last activity:** 2026-12-15T01:31:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-03 | **URL:** https://github.com/scverse/scvi-tools/pull/3767

Backport PR #3766: docs: updated for mlx

## #3765: Backport PR #3764 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3765 | **Last activity:** 2026-12-15T01:31:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-31 | **URL:** https://github.com/scverse/scvi-tools/pull/3765

Backport PR #3764: [pre-commit.ci] pre-commit autoupdate

## #3761: Backport PR #3760 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3761 | **Last activity:** 2026-12-15T01:31:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-24 | **URL:** https://github.com/scverse/scvi-tools/pull/3761

Backport PR #3760: [pre-commit.ci] pre-commit autoupdate

## #3758: Backport PR #3756 on branch 1.4.x (fix: use persistent=False for n_obs_per_sample buffer in TorchMRVAE to avoid state_dict conflict on load of custom dataloader module)
**PR:** #3758 | **Last activity:** 2026-12-15T01:31:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-22 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3758

Backport PR #3756: fix: use persistent=False for n_obs_per_sample buffer in TorchMRVAE to avoid state_dict conflict on load of custom dataloader module

## #3753: Backport PR #3752 on branch 1.4.x (ci: Update for codecov definitions with carry‑forward flags.)
**PR:** #3753 | **Last activity:** 2026-12-15T01:31:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-17 | **URL:** https://github.com/scverse/scvi-tools/pull/3753

Backport PR #3752: ci: Update for codecov definitions with carry‑forward flags.

## #3751: Backport PR #3750 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3751 | **Last activity:** 2026-12-15T01:30:55Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-16 | **URL:** https://github.com/scverse/scvi-tools/pull/3751

Backport PR #3750: [pre-commit.ci] pre-commit autoupdate

## #3755: Backport PR #3749 on branch 1.4.x (fix: PyTorch MRVI to match JAX implementation and work on GPU)
**PR:** #3755 | **Last activity:** 2026-12-15T01:30:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-19 | **Labels:** jax, nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3755

Backport PR #3749: fix: PyTorch MRVI to match JAX implementation and work on GPU

## #3747: Backport PR #3746 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3747 | **Last activity:** 2026-12-15T01:30:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3747

Backport PR #3746: [pre-commit.ci] pre-commit autoupdate

## #3745: Backport PR #3743 on branch 1.4.x (tests: change download files from github repo of scvi-data to scverse s3)
**PR:** #3745 | **Last activity:** 2026-12-15T01:30:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-09 | **Labels:** autotune, internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3745

Backport PR #3743: tests: change download files from github repo of scvi-data to scverse s3

## #3772: Backport PR #3741 on branch 1.4.x (docs: added docs for LLM agent integration with scvi-tools)
**PR:** #3772 | **Last activity:** 2026-12-15T01:30:15Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-09 | **Labels:** macos tests | **URL:** https://github.com/scverse/scvi-tools/pull/3772

Backport PR #3741: docs: added docs for LLM agent integration with scvi-tools

## #3740: Backport PR #3739 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3740 | **Last activity:** 2026-12-15T01:30:05Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-03 | **URL:** https://github.com/scverse/scvi-tools/pull/3740

Backport PR #3739: docs: automated update of tutorials

## #3737: Backport PR #3736 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3737 | **Last activity:** 2026-12-15T01:29:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-02 | **URL:** https://github.com/scverse/scvi-tools/pull/3737

Backport PR #3736: [pre-commit.ci] pre-commit autoupdate

## #3735: Backport PR #3733 on branch 1.4.x (fix: scvi-hub tests)
**PR:** #3735 | **Last activity:** 2026-12-15T01:29:45Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-02 | **Labels:** private tests | **URL:** https://github.com/scverse/scvi-tools/pull/3735

Backport PR #3733: fix: scvi-hub tests

## #3731: Backport PR #3730 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3731 | **Last activity:** 2026-12-15T01:29:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3731

Backport PR #3730: docs: automated update of tutorials

## #3732: Backport PR #3728 on branch 1.4.x (release: Prepare for release 1.4.2)
**PR:** #3732 | **Last activity:** 2026-12-15T01:29:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3732

Backport PR #3728: release: Prepare for release 1.4.2

## #3779: Backport PR #3727 on branch 1.4.x (docs: add documentation for new differential abundance method)
**PR:** #3779 | **Last activity:** 2026-12-15T01:29:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-04-13 | **Labels:** user guide | **URL:** https://github.com/scverse/scvi-tools/pull/3779

Backport PR #3727: docs: add documentation for new differential abundance method

## #3726: Backport PR #3725 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3726 | **Last activity:** 2026-12-15T01:29:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-24 | **URL:** https://github.com/scverse/scvi-tools/pull/3726

Backport PR #3725: [pre-commit.ci] pre-commit autoupdate

## #3729: Backport PR #3722 on branch 1.4.x (feat: MLX SCVI addons)
**PR:** #3729 | **Last activity:** 2026-12-15T01:28:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-26 | **Labels:** macos tests | **URL:** https://github.com/scverse/scvi-tools/pull/3729

Backport PR #3722: feat: MLX SCVI addons

## #3721: Backport PR #3720 on branch 1.4.x (tests: adding scheduled flag to work only from scverse/scvi-tools repo)
**PR:** #3721 | **Last activity:** 2026-12-15T01:28:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3721

Backport PR #3720: tests: adding scheduled flag to work only from scverse/scvi-tools repo

## #3718: Backport PR #3717 on branch 1.4.x (feat: Added support for MutliGPU & covariates in JaxSCVI, and put MRVI default to Torch instread of JAX)
**PR:** #3718 | **Last activity:** 2026-12-15T01:28:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-19 | **Labels:** jax | **URL:** https://github.com/scverse/scvi-tools/pull/3718

Backport PR #3717: feat: Added support for MutliGPU & covariates in JaxSCVI, and put MRVI default to Torch instread of JAX

## #3716: Backport PR #3715 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3716 | **Last activity:** 2026-12-15T01:28:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-17 | **URL:** https://github.com/scverse/scvi-tools/pull/3716

Backport PR #3715: [pre-commit.ci] pre-commit autoupdate

## #3714: Backport PR #3712 on branch 1.4.x (fix: in mlflow, add index to tables for better aggregations and visualizations)
**PR:** #3714 | **Last activity:** 2026-12-15T01:28:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-16 | **Labels:** mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3714

Backport PR #3712: fix: in mlflow, add index to tables for better aggregations and visualizations

## #3710: Backport PR #3708 on branch 1.4.x (fix: update for the resolvi IS again)
**PR:** #3710 | **Last activity:** 2026-12-15T01:28:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-11 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3710

Backport PR #3708: fix: update for the resolvi IS again

## #3706: Backport PR #3705 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3706 | **Last activity:** 2026-12-15T01:27:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3706

Backport PR #3705: [pre-commit.ci] pre-commit autoupdate

## #3704: Backport PR #3703 on branch 1.4.x (refactor: improve slow tests in scvi-tools and put all jax tests under new flag)
**PR:** #3704 | **Last activity:** 2026-12-15T01:27:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3704

Backport PR #3703: refactor: improve slow tests in scvi-tools and put all jax tests under new flag

## #3723: Backport PR #3701 on branch 1.4.x (feat: Resolvi fix)
**PR:** #3723 | **Last activity:** 2026-12-15T01:27:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-23 | **Labels:** windows tests | **URL:** https://github.com/scverse/scvi-tools/pull/3723

Backport PR #3701: feat: Resolvi fix

## #3707: Backport PR #3697 on branch 1.4.x (fix: Revert the resolvi flag of IS)
**PR:** #3707 | **Last activity:** 2026-12-15T01:27:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-10 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3707

Backport PR #3697: fix: Revert the resolvi flag of IS

## #3695: Backport PR #3694 on branch 1.4.x (Fix: Numpyro updates for dist.Normal that affects MrVI JAX)
**PR:** #3695 | **Last activity:** 2026-12-15T01:27:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-01 | **Labels:** optional tests, nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3695

Backport PR #3694: Fix: Numpyro updates for dist.Normal that affects MrVI JAX

## #3692: Backport PR #3691 on branch 1.4.x (Fix: case of loading a minified adata into a non-minified-model)
**PR:** #3692 | **Last activity:** 2026-12-15T01:27:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-01 | **Labels:** hub, private tests, optional tests, internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3692

Backport PR #3691: Fix: case of loading a minified adata into a non-minified-model

## #3693: Backport PR #3690 on branch 1.4.x (Feat: Add support for running scVI-Tools on TPU)
**PR:** #3693 | **Last activity:** 2026-12-15T01:26:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-01 | **Labels:** cuda tests, nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3693

Backport PR #3690: Feat: Add support for running scVI-Tools on TPU

## #3686: Backport PR #3685 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3686 | **Last activity:** 2026-12-15T01:26:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-01-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3686

Backport PR #3685: [pre-commit.ci] pre-commit autoupdate

## #3681: Backport PR #3680 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3681 | **Last activity:** 2026-12-15T01:26:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-01-21 | **URL:** https://github.com/scverse/scvi-tools/pull/3681

Backport PR #3680: [pre-commit.ci] pre-commit autoupdate

## #3696: Backport PR #3679 on branch 1.4.x (fix: Adding a flag of whether to run Importance Sampling in RESOLVI Differential Experssion)
**PR:** #3696 | **Last activity:** 2026-12-15T01:26:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-01 | **Labels:** cuda tests, optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3696

Backport PR #3679: fix: Adding a flag of whether to run Importance Sampling in RESOLVI Differential Experssion

## #3678: Backport PR #3677 on branch 1.4.x (Tests: Added dispersion tests, including for scviva (+support))
**PR:** #3678 | **Last activity:** 2026-12-15T01:26:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3678

Backport PR #3677: Tests: Added dispersion tests, including for scviva (+support)

## #3671: Backport PR #3670 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3671 | **Last activity:** 2026-12-15T01:26:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-01-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3671

Backport PR #3670: [pre-commit.ci] pre-commit autoupdate

## #3668: Backport PR #3667 on branch 1.4.x (refactor: Changing figshare storage to SCVERSE S3)
**PR:** #3668 | **Last activity:** 2026-12-15T01:25:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-01-08 | **Labels:** internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3668

Backport PR #3667: refactor: Changing figshare storage to SCVERSE S3

## #3675: Backport PR #3666 on branch 1.4.x (feat: Introduce plan/trainer config objects with merge helpers. (#2904))
**PR:** #3675 | **Last activity:** 2026-12-15T01:25:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-01-15 | **Labels:** autotune, hub, cuda tests, custom_dataloader, optional tests, internet tests, nonJAX, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3675

Backport PR #3666: feat: Introduce plan/trainer config objects with merge helpers. (#2904)

## #3661: Backport PR #3660 on branch 1.4.x (fix: IG gets cont and categ covs in the reverse order)
**PR:** #3661 | **Last activity:** 2026-12-15T01:25:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-31 | **URL:** https://github.com/scverse/scvi-tools/pull/3661

Backport PR #3660: fix: IG gets cont and categ covs in the reverse order

## #3659: Backport PR #3658 on branch 1.4.x (Fix: Resolvi module lognormal calculation)
**PR:** #3659 | **Last activity:** 2026-12-15T01:25:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-28 | **URL:** https://github.com/scverse/scvi-tools/pull/3659

Backport PR #3658: Fix: Resolvi module lognormal calculation

## #3657: Backport PR #3656 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3657 | **Last activity:** 2026-12-15T01:25:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3657

Backport PR #3656: [pre-commit.ci] pre-commit autoupdate

## #3652: Backport PR #3651 on branch 1.4.x (Fix: checkpointing for TOTALVI)
**PR:** #3652 | **Last activity:** 2026-12-15T01:25:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3652

Backport PR #3651: Fix: checkpointing for TOTALVI

## #3654: Backport PR #3649 on branch 1.4.x (Fix bug in computing MRVI stratifications for adata other than self.adata)
**PR:** #3654 | **Last activity:** 2026-12-15T01:24:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3654

Backport PR #3649: Fix bug in computing MRVI stratifications for adata other than self.adata

## #3653: Backport PR #3648 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3653 | **Last activity:** 2026-12-15T01:24:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3653

Backport PR #3648: [pre-commit.ci] pre-commit autoupdate

## #3646: Backport PR #3643 on branch 1.4.x (release: prepare files for release v1.4.1)
**PR:** #3646 | **Last activity:** 2026-12-15T01:24:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-10 | **Labels:** autotune, cuda tests, private tests, resolution tests, custom_dataloader, optional tests, internet tests, macos tests, nonJAX, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3646

Backport PR #3643: release: prepare files for release v1.4.1

## #3642: Backport PR #3641 on branch 1.4.x (fix: issue with mrvi in lamin custom dataloader)
**PR:** #3642 | **Last activity:** 2026-12-15T01:24:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-09 | **Labels:** custom_dataloader, optional tests, nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3642

Backport PR #3641: fix: issue with mrvi in lamin custom dataloader

## #3640: Backport PR #3639 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3640 | **Last activity:** 2026-12-15T01:24:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3640

Backport PR #3639: [pre-commit.ci] pre-commit autoupdate

## #3689: Backport PR #3638 on branch 1.4.x (refactor: pandas3 support)
**PR:** #3689 | **Last activity:** 2026-12-15T01:24:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-01-28 | **Labels:** autotune, cuda tests, private tests, custom_dataloader, optional tests, internet tests, nonJAX, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3689

Backport PR #3638: refactor: pandas3 support

## #3633: Backport PR #3632 on branch 1.4.x (build: support for ray 2.51+, igraph 1.0.0+)
**PR:** #3633 | **Last activity:** 2026-12-15T01:23:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-08 | **Labels:** autotune, internet tests, windows tests | **URL:** https://github.com/scverse/scvi-tools/pull/3633

Backport PR #3632: build: support for ray 2.51+, igraph 1.0.0+

## #3631: Backport PR #3630 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3631 | **Last activity:** 2026-12-15T01:23:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-02 | **URL:** https://github.com/scverse/scvi-tools/pull/3631

Backport PR #3630: [pre-commit.ci] pre-commit autoupdate

## #3634: Backport PR #3629 on branch 1.4.x (Fix: batch size setting problem in ContrastiveVI)
**PR:** #3634 | **Last activity:** 2026-12-15T01:23:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3634

Backport PR #3629: Fix: batch size setting problem in ContrastiveVI

## #3637: Backport PR #3628 on branch 1.4.x (Fix: loading a model with adata=None and adata not exists)
**PR:** #3637 | **Last activity:** 2026-12-15T01:23:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3637

Backport PR #3628: Fix: loading a model with adata=None and adata not exists

## #3635: Backport PR #3622 on branch 1.4.x (fix: use the modality name and not hard coded "rna" or "atac" in multivi)
**PR:** #3635 | **Last activity:** 2026-12-15T01:23:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3635

Backport PR #3622: fix: use the modality name and not hard coded "rna" or "atac" in multivi

## #3852: Backport PR #3620 on branch 1.4.x (feat: Adding support for Annbatch)
**PR:** #3852 | **Last activity:** 2026-12-15T01:23:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-06-17 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3852

Backport PR #3620: feat: Adding support for Annbatch

## #3724: Backport PR #3618 on branch 1.4.x (feat: add differential abundance for scvi-tools models)
**PR:** #3724 | **Last activity:** 2026-12-15T01:22:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3724

Backport PR #3618: feat: add differential abundance for scvi-tools models

## #3619: Backport PR #3617 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3619 | **Last activity:** 2026-12-15T01:22:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-25 | **URL:** https://github.com/scverse/scvi-tools/pull/3619

Backport PR #3617: [pre-commit.ci] pre-commit autoupdate

## #3636: Backport PR #3615 on branch 1.4.x (fix: loading mechanism for new mrvi)
**PR:** #3636 | **Last activity:** 2026-12-15T01:22:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-12-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3636

Backport PR #3615: fix: loading mechanism for new mrvi

## #3614: Backport PR #3613 on branch 1.4.x (fix: reduce number of default mc_samples in DE so vmap will work for pytorch MRVI with GPU)
**PR:** #3614 | **Last activity:** 2026-12-15T01:22:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-20 | **URL:** https://github.com/scverse/scvi-tools/pull/3614

Backport PR #3613: fix: reduce number of default mc_samples in DE so vmap will work for pytorch MRVI with GPU

## #3610: Backport PR #3609 on branch 1.4.x (docs: mrvi reference)
**PR:** #3610 | **Last activity:** 2026-12-15T01:22:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3610

Backport PR #3609: docs: mrvi reference

## #3942: Backport PR #3607 on branch 1.5.x (refactor: use the scverse cookiecutter template)
**PR:** #3942 | **Last activity:** 2026-12-15T01:22:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-07-28 | **Labels:** autotune, hub, cuda tests, custom_dataloader, optional tests, internet tests, windows tests, macos tests, mlflow, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3942

Backport PR #3607: refactor: use the scverse cookiecutter template

## #3608: Backport PR #3606 on branch 1.4.x (docs: adding scvi-hub reference)
**PR:** #3608 | **Last activity:** 2026-12-15T01:21:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3608

Backport PR #3606: docs: adding scvi-hub reference

## #3604: Backport PR #3603 on branch 1.4.x (Update contributing guide link in README.md)
**PR:** #3604 | **Last activity:** 2026-12-15T01:21:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3604

Backport PR #3603: Update contributing guide link in README.md

## #3605: Backport PR #3602 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3605 | **Last activity:** 2026-12-15T01:21:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3605

Backport PR #3602: [pre-commit.ci] pre-commit autoupdate

## #3612: Backport PR #3601 on branch 1.4.x (fix: Added a fix to all models that fail using external indices w/o test indices)
**PR:** #3612 | **Last activity:** 2026-12-15T01:21:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-19 | **Labels:** private tests | **URL:** https://github.com/scverse/scvi-tools/pull/3612

Backport PR #3601: fix: Added a fix to all models that fail using external indices w/o test indices

## #3719: Backport PR #3598 on branch 1.4.x (feat: Support for MLX in scvi model)
**PR:** #3719 | **Last activity:** 2026-12-15T01:21:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-02-19 | **Labels:** macos tests | **URL:** https://github.com/scverse/scvi-tools/pull/3719

Backport PR #3598: feat: Support for MLX in scvi model

## #3597: Backport PR #3596 on branch 1.4.x (docs: additional typos fix by AI for docstrings of functions)
**PR:** #3597 | **Last activity:** 2026-12-15T01:21:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3597

Backport PR #3596: docs: additional typos fix by AI for docstrings of functions

## #3591: Backport PR #3588 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3591 | **Last activity:** 2026-12-15T01:20:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-11 | **URL:** https://github.com/scverse/scvi-tools/pull/3591

Backport PR #3588: [pre-commit.ci] pre-commit autoupdate

## #3590: Backport PR #3587 on branch 1.4.x (docs: Fixes to docs that were done using AI agent)
**PR:** #3590 | **Last activity:** 2026-12-15T01:20:45Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-11 | **URL:** https://github.com/scverse/scvi-tools/pull/3590

Backport PR #3587: docs: Fixes to docs that were done using AI agent

## #3592: Backport PR #3586 on branch 1.4.x (fix: torch mrvi inference on gpu)
**PR:** #3592 | **Last activity:** 2026-12-15T01:20:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-11 | **URL:** https://github.com/scverse/scvi-tools/pull/3592

Backport PR #3586: fix: torch mrvi inference on gpu

## #3584: Backport PR #3583 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3584 | **Last activity:** 2026-12-15T01:20:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-06 | **URL:** https://github.com/scverse/scvi-tools/pull/3584

Backport PR #3583: docs: automated update of tutorials

## #3582: Backport PR #3581 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3582 | **Last activity:** 2026-12-15T01:20:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3582

Backport PR #3581: [pre-commit.ci] pre-commit autoupdate

## #3594: Backport PR #3580 on branch 1.4.x (feat: Add configurable mudata filename during autotune run)
**PR:** #3594 | **Last activity:** 2026-12-15T01:20:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-11 | **Labels:** autotune | **URL:** https://github.com/scverse/scvi-tools/pull/3594

Backport PR #3580: feat: Add configurable mudata filename during autotune run

## #3593: Backport PR #3579 on branch 1.4.x (Feat: Adding get_normalized_expression to mrvi in torch)
**PR:** #3593 | **Last activity:** 2026-12-15T01:19:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-11 | **URL:** https://github.com/scverse/scvi-tools/pull/3593

Backport PR #3579: Feat: Adding get_normalized_expression to mrvi in torch

## #3577: Backport PR #3576 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3577 | **Last activity:** 2026-12-15T01:19:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-10-28 | **URL:** https://github.com/scverse/scvi-tools/pull/3577

Backport PR #3576: [pre-commit.ci] pre-commit autoupdate

## #3810: Backport PR #3575 on branch 1.4.x (Model: DiagVI (new))
**PR:** #3810 | **Last activity:** 2026-12-15T01:19:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-05-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3810

Backport PR #3575: Model: DiagVI (new)

## #3595: Backport PR #3573 on branch 1.4.x (Feat: ML FLow integration)
**PR:** #3595 | **Last activity:** 2026-12-15T01:19:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-11 | **Labels:** mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3595

Backport PR #3573: Feat: ML FLow integration

## #3569: Backport PR #3568 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3569 | **Last activity:** 2026-12-15T01:19:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-10-21 | **URL:** https://github.com/scverse/scvi-tools/pull/3569

Backport PR #3568: [pre-commit.ci] pre-commit autoupdate

## #3567: Backport PR #3566 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3567 | **Last activity:** 2026-12-15T01:19:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-10-20 | **URL:** https://github.com/scverse/scvi-tools/pull/3567

Backport PR #3566: docs: automated update of tutorials

## #3565: Backport PR #3564 on branch 1.4.x (release: Release 1.4.0.post1)
**PR:** #3565 | **Last activity:** 2026-12-15T01:18:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-10-20 | **URL:** https://github.com/scverse/scvi-tools/pull/3565

Backport PR #3564: release: Release 1.4.0.post1

## #3757: Backport PR #3563 on branch 1.4.x (build: Adding support for python3.14)
**PR:** #3757 | **Last activity:** 2026-12-15T01:18:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-03-22 | **Labels:** jax, autotune, hub, cuda tests, private tests, resolution tests, custom_dataloader, optional tests, internet tests, windows tests, macos tests, nonJAX, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3757

Backport PR #3563: build: Adding support for python3.14 [WIP]

## #3562: Backport PR #3561 on branch 1.4.x (Fix: Update totalvi legacy load function with new state_dict parameters)
**PR:** #3562 | **Last activity:** 2026-12-15T01:18:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-10-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3562

Backport PR #3561: Fix: Update totalvi legacy load function with new state_dict parameters

## #3559: Backport PR #3558 on branch 1.4.x (test: removing jax from test-suite)
**PR:** #3559 | **Last activity:** 2026-12-15T01:18:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-10-19 | **Labels:** nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3559

Backport PR #3558: test: removing jax from test-suite

## #3560: Backport PR #3556 on branch 1.4.x (Fix: Elaborate on exception during training start crash)
**PR:** #3560 | **Last activity:** 2026-12-15T01:18:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-10-19 | **Labels:** jax | **URL:** https://github.com/scverse/scvi-tools/pull/3560

Backport PR #3556: Fix: Elaborate on exception during training start crash

## #3553: Backport PR #3551 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3553 | **Last activity:** 2026-12-15T01:18:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-10-15 | **URL:** https://github.com/scverse/scvi-tools/pull/3553

Backport PR #3551: [pre-commit.ci] pre-commit autoupdate

## #3550: Backport PR #3548 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3550 | **Last activity:** 2026-12-15T01:17:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-30 | **URL:** https://github.com/scverse/scvi-tools/pull/3550

Backport PR #3548: [pre-commit.ci] pre-commit autoupdate

## #3555: Backport PR #3545 on branch 1.4.x (feat: Adding support for mudata in scib-metrics optimization)
**PR:** #3555 | **Last activity:** 2026-12-15T01:17:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-10-15 | **Labels:** autotune | **URL:** https://github.com/scverse/scvi-tools/pull/3555

Backport PR #3545: feat: Adding support for mudata in scib-metrics optimization

## #3544: Backport PR #3543 on branch 1.4.x (Fix in non multiGPU training to have history saved in memory, and not on disk by default)
**PR:** #3544 | **Last activity:** 2026-12-15T01:17:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-28 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3544

Backport PR #3543: Fix in non multiGPU training to have history saved in memory, and not on disk by default

## #3542: Backport PR #3540 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3542 | **Last activity:** 2026-12-15T01:17:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-25 | **URL:** https://github.com/scverse/scvi-tools/pull/3542

Backport PR #3540: [pre-commit.ci] pre-commit autoupdate

## #3547: Backport PR #3538 on branch 1.4.x (fix: UnboundLocalError for sliced_data in AnnTorchDataset.__getitem__)
**PR:** #3547 | **Last activity:** 2026-12-15T01:17:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-29 | **Labels:** custom_dataloader, optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3547

Backport PR #3538: fix: UnboundLocalError for sliced_data in AnnTorchDataset.__getitem__

## #3554: Backport PR #3534 on branch 1.4.x (test: fixing lamin tests)
**PR:** #3554 | **Last activity:** 2026-12-15T01:17:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-10-15 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3554

Backport PR #3534: test: fixing lamin tests

## #3533: Backport PR #3532 on branch 1.4.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3533 | **Last activity:** 2026-12-15T01:16:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-16 | **URL:** https://github.com/scverse/scvi-tools/pull/3533

Backport PR #3532: [pre-commit.ci] pre-commit autoupdate

## #3531: Backport PR #3530 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3531 | **Last activity:** 2026-12-15T01:16:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3531

Backport PR #3530: docs: automated update of tutorials

## #3529: Backport PR #3527 on branch 1.4.x (docs: automated update of tutorials)
**PR:** #3529 | **Last activity:** 2026-12-15T01:16:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3529

Backport PR #3527: docs: automated update of tutorials

## #3528: Backport PR #3526 on branch 1.4.x (release: v1.4)
**PR:** #3528 | **Last activity:** 2026-12-15T01:16:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3528

Backport PR #3526: release: v1.4

## #3525: Backport PR #3524 on branch 1.3.x (feat: expose solver paramter to becnhmarker during autotune)
**PR:** #3525 | **Last activity:** 2026-12-15T01:16:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3525

Backport PR #3524: feat: expose solver paramter to becnhmarker during autotune

## #3519: Backport PR #3517 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3519 | **Last activity:** 2026-12-15T01:16:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-11 | **URL:** https://github.com/scverse/scvi-tools/pull/3519

Backport PR #3517: docs: automated update of tutorials

## #3518: Backport PR #3516 on branch 1.3.x (Fix: Added missing model history in case of MultiGPU and able to log on step)
**PR:** #3518 | **Last activity:** 2026-12-15T01:15:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-11 | **Labels:** autotune, hub, cuda tests, private tests, custom_dataloader, optional tests, internet tests, cuda optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3518

Backport PR #3516: Fix: Added missing model history in case of MultiGPU and able to log on step

## #3511: Backport PR #3510 on branch 1.3.x (test: update test files with py313 pre stage)
**PR:** #3511 | **Last activity:** 2026-12-15T01:15:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3511

Backport PR #3510: test: update test files with py313 pre stage

## #3509: Backport PR #3508 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3509 | **Last activity:** 2026-12-15T01:15:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3509

Backport PR #3508: docs: automated update of tutorials

## #3515: Backport PR #3506 on branch 1.3.x (tests: change the tests to be on py3.13 by default)
**PR:** #3515 | **Last activity:** 2026-12-15T01:15:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-10 | **Labels:** autotune, hub, cuda tests, private tests, custom_dataloader, optional tests, internet tests, cuda optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3515

Backport PR #3506: tests: change the tests to be on py3.13 by default

## #3505: Backport PR #3504 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3505 | **Last activity:** 2026-12-15T01:15:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3505

Backport PR #3504: [pre-commit.ci] pre-commit autoupdate

## #3503: Backport PR #3502 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3503 | **Last activity:** 2026-12-15T01:15:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-07 | **URL:** https://github.com/scverse/scvi-tools/pull/3503

Backport PR #3502: docs: automated update of tutorials

## #3513: Backport PR #3501 on branch 1.3.x (feat: add a checkpoint to trainer fit)
**PR:** #3513 | **Last activity:** 2026-12-15T01:14:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-10 | **URL:** https://github.com/scverse/scvi-tools/pull/3513

Backport PR #3501: feat: add a checkpoint to trainer fit

## #3514: Backport PR #3498 on branch 1.3.x (feat: mrVI backend parameter for torch or jax implementation)
**PR:** #3514 | **Last activity:** 2026-12-15T01:14:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-10 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3514

Backport PR #3498: feat: mrVI backend parameter for torch or jax implementation

## #3496: Backport PR #3495 on branch 1.3.x (update CytoVI docstrings/ fix RTD rendering issues)
**PR:** #3496 | **Last activity:** 2026-12-15T01:14:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-03 | **URL:** https://github.com/scverse/scvi-tools/pull/3496

Backport PR #3495: update CytoVI docstrings/ fix RTD rendering issues

## #3523: Backport PR #3494 on branch 1.3.x (feat: scviva scarches)
**PR:** #3523 | **Last activity:** 2026-12-15T01:14:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3523

Backport PR #3494: feat: scviva scarches

## #3493: Backport PR #3492 on branch 1.3.x (docs: more docs updates v2)
**PR:** #3493 | **Last activity:** 2026-12-15T01:14:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-02 | **URL:** https://github.com/scverse/scvi-tools/pull/3493

Backport PR #3492: docs: more docs updates v2

## #3491: Backport PR #3489 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3491 | **Last activity:** 2026-12-15T01:14:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3491

Backport PR #3489: [pre-commit.ci] pre-commit autoupdate

## #3490: Backport PR #3488 on branch 1.3.x (docs: more docs links update)
**PR:** #3490 | **Last activity:** 2026-12-15T01:13:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3490

Backport PR #3488: docs: more docs links update

## #3487: Backport PR #3484 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3487 | **Last activity:** 2026-12-15T01:13:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3487

Backport PR #3484: [pre-commit.ci] pre-commit autoupdate

## #3480: Backport PR #3478 on branch 1.3.x (test: additional tests for scviva DE)
**PR:** #3480 | **Last activity:** 2026-12-15T01:13:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-20 | **URL:** https://github.com/scverse/scvi-tools/pull/3480

Backport PR #3478: additional tests for scviva DE

## #3479: Backport PR #3477 on branch 1.3.x (feat: Fix scarches surgery in SysVI)
**PR:** #3479 | **Last activity:** 2026-12-15T01:13:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3479

Backport PR #3477: feat: Fix scarches surgery in SysVI

## #3476: Backport PR #3474 on branch 1.3.x (docs: change location of mrvi,tahoe100,custom_dl new tutorials)
**PR:** #3476 | **Last activity:** 2026-12-15T01:13:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3476

Backport PR #3474: docs: change location of mrvi,tahoe100,custom_dl new tutorials

## #3475: Backport PR #3473 on branch 1.3.x (Fix: update several models' differential_accessibility issues)
**PR:** #3475 | **Last activity:** 2026-12-15T01:13:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3475

Backport PR #3473: Fix: update several models' differential_accessibility issues

## #3471: Backport PR #3469 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3471 | **Last activity:** 2026-12-15T01:12:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3471

Backport PR #3469: [pre-commit.ci] pre-commit autoupdate

## #3464: Backport PR #3463 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3464 | **Last activity:** 2026-12-15T01:12:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3464

Backport PR #3463: [pre-commit.ci] pre-commit autoupdate

## #3462: Backport PR #3461 on branch 1.3.x (Fix: tileDB custom dataloader model with covariates, save and load)
**PR:** #3462 | **Last activity:** 2026-12-15T01:12:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-11 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3462

Backport PR #3461: Fix: tileDB custom dataloader model with covariates, save and load

## #3458: Backport PR #3457 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3458 | **Last activity:** 2026-12-15T01:12:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3458

Backport PR #3457: [pre-commit.ci] pre-commit autoupdate

## #3467: Backport PR #3456 on branch 1.3.x (feat: CytoVI)
**PR:** #3467 | **Last activity:** 2026-12-15T01:12:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3467

Backport PR #3456: feat: CytoVI

## #3455: Backport PR #3451 on branch 1.3.x (test: Put the slowest unit tests under tags)
**PR:** #3455 | **Last activity:** 2026-12-15T01:12:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3455

Backport PR #3451: test: Put the slowest unit tests under tags

## #3450: Backport PR #3446 on branch 1.3.x (fix: need to have criticism module in init of scvi-tools)
**PR:** #3450 | **Last activity:** 2026-12-15T01:11:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-03 | **URL:** https://github.com/scverse/scvi-tools/pull/3450

Backport PR #3446: fix: need to have criticism module in init of scvi-tools

## #3447: Backport PR #3444 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3447 | **Last activity:** 2026-12-15T01:11:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-31 | **URL:** https://github.com/scverse/scvi-tools/pull/3447

Backport PR #3444: [pre-commit.ci] pre-commit autoupdate

## #3481: Backport PR #3443 on branch 1.3.x (feat: Downstream Analysis functions multi GPU support)
**PR:** #3481 | **Last activity:** 2026-12-15T01:11:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-21 | **Labels:** multiGPU tests | **URL:** https://github.com/scverse/scvi-tools/pull/3481

Backport PR #3443: feat: Downstream Analysis functions multi GPU support

## #3468: Backport PR #3441 on branch 1.3.x (build: Dropping the support of python 3.10 in scvi-tools v1.4)
**PR:** #3468 | **Last activity:** 2026-12-15T01:11:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-08-18 | **Labels:** autotune, cuda tests, private tests, custom_dataloader, optional tests, internet tests, cuda optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3468

Backport PR #3441: build: Dropping the support of python 3.10 in scvi-tools v1.4

## #3440: Backport PR #3439 on branch 1.3.x (fix: update the colab test , to be version agnostic)
**PR:** #3440 | **Last activity:** 2026-12-15T01:11:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-23 | **Labels:** internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3440

Backport PR #3439: fix: update the colab test , to be version agnostic

## #3436: Backport PR #3434 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3436 | **Last activity:** 2026-12-15T01:11:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3436

Backport PR #3434: docs: automated update of tutorials

## #3437: Backport PR #3430 on branch 1.3.x (fix: add SupervisedModuleClass to the classifier )
**PR:** #3437 | **Last activity:** 2026-12-15T01:10:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3437

Backport PR #3430: fix: add SupervisedModuleClass to the classifier

## #3428: Backport PR #3427 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3428 | **Last activity:** 2026-12-15T01:10:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3428

Backport PR #3427: [pre-commit.ci] pre-commit autoupdate

## #3520: Backport PR #3426 on branch 1.3.x (Refactor: Make Jax optional dependency)
**PR:** #3520 | **Last activity:** 2026-12-15T01:10:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-11 | **Labels:** autotune, hub, cuda tests, private tests, custom_dataloader, optional tests, internet tests, cuda optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3520

Backport PR #3426: Refactor: Make Jax optional dependency

## #3425: Backport PR #3424 on branch 1.3.x (build: Added matplotlib as a dep for scVIVA)
**PR:** #3425 | **Last activity:** 2026-12-15T01:10:25Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-16 | **URL:** https://github.com/scverse/scvi-tools/pull/3425

Backport PR #3424: build: Added matplotlib as a dep for scVIVA

## #3423: Backport PR #3422 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3423 | **Last activity:** 2026-12-15T01:10:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-15 | **URL:** https://github.com/scverse/scvi-tools/pull/3423

Backport PR #3422: [pre-commit.ci] pre-commit autoupdate

## #3433: Backport PR #3420 on branch 1.3.x (refactor: remove DEPRECATED SaveBestState class )
**PR:** #3433 | **Last activity:** 2026-12-15T01:10:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3433

Backport PR #3420: refactor: remove DEPRECATED SaveBestState class

## #3438: Backport PR #3418 on branch 1.3.x (Fix: DE)
**PR:** #3438 | **Last activity:** 2026-12-15T01:09:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3438

Backport PR #3418: Fix: DE

## #3435: Backport PR #3417 on branch 1.3.x (Fix: remove a bad legacy code in archesmixin)
**PR:** #3435 | **Last activity:** 2026-12-15T01:09:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-23 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3435

Backport PR #3417: Fix: remove a bad legacy code in archesmixin

## #3415: Backport PR #3414 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3415 | **Last activity:** 2026-12-15T01:09:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3415

Backport PR #3414: [pre-commit.ci] pre-commit autoupdate

## #3413: Backport PR #3412 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3413 | **Last activity:** 2026-12-15T01:09:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-06 | **URL:** https://github.com/scverse/scvi-tools/pull/3413

Backport PR #3412: docs: automated update of tutorials

## #3410: Backport PR #3409 on branch 1.3.x (docs: user guide docs links)
**PR:** #3410 | **Last activity:** 2026-12-15T01:09:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-06 | **URL:** https://github.com/scverse/scvi-tools/pull/3410

Backport PR #3409: docs: user guide docs links

## #3408: Backport PR #3407 on branch 1.3.x (docs: user guide docs links)
**PR:** #3408 | **Last activity:** 2026-12-15T01:09:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-06 | **URL:** https://github.com/scverse/scvi-tools/pull/3408

Backport PR #3407: docs: user guide docs links

## #3406: Backport PR #3405 on branch 1.3.x (docs: totalanvi docs links)
**PR:** #3406 | **Last activity:** 2026-12-15T01:08:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-06 | **URL:** https://github.com/scverse/scvi-tools/pull/3406

Backport PR #3405: docs: totalanvi docs links

## #3404: Backport PR #3403 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3404 | **Last activity:** 2026-12-15T01:08:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3404

Backport PR #3403: [pre-commit.ci] pre-commit autoupdate

## #3411: Backport PR #3401 on branch 1.3.x (tests: added colab test function)
**PR:** #3411 | **Last activity:** 2026-12-15T01:08:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-07-06 | **Labels:** internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3411

Backport PR #3401: tests: added colab test function

## #3400: Backport PR #3399 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3400 | **Last activity:** 2026-12-15T01:08:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3400

Backport PR #3399: docs: automated update of tutorials

## #3397: Backport PR #3396 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3397 | **Last activity:** 2026-12-15T01:08:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3397

Backport PR #3396: docs: automated update of tutorials

## #3395: Backport PR #3394 on branch 1.3.x (Update _utils.py)
**PR:** #3395 | **Last activity:** 2026-12-15T01:08:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3395

Backport PR #3394: Update _utils.py

## #3398: Backport PR #3393 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3398 | **Last activity:** 2026-12-15T01:07:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3398

Backport PR #3393: [pre-commit.ci] pre-commit autoupdate

## #3392: Backport PR #3389 on branch 1.3.x (docs: update Tahoe100M cells tutorial)
**PR:** #3392 | **Last activity:** 2026-12-15T01:07:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3392

Backport PR #3389: docs: update Tahoe100M cells tutorial

## #3387: Backport PR #3385 on branch 1.3.x (release: scvi-tools 1.3.2)
**PR:** #3387 | **Last activity:** 2026-12-15T01:07:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3387

Backport PR #3385: release: scvi-tools 1.3.2

## #3386: Backport PR #3384 on branch 1.3.x (fix: raise error on no model)
**PR:** #3386 | **Last activity:** 2026-12-15T01:07:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3386

Backport PR #3384: fix: raise error on no model

## #3621: Backport PR #3380 on branch 1.4.x (Feat: Update DestVI V2 model )
**PR:** #3621 | **Last activity:** 2026-12-15T01:07:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-11-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3621

Backport PR #3380: Feat: Update DestVI V2 model

## #3388: Backport PR #3379 on branch 1.3.x (fix: scVIVA test names, minify functions)
**PR:** #3388 | **Last activity:** 2026-12-15T01:07:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3388

Backport PR #3379: fix: scVIVA test names, minify functions

## #3374: Backport PR #3373 on branch 1.3.x (fix: Perplexity calculation in Amortized LDA)
**PR:** #3374 | **Last activity:** 2026-12-15T01:06:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-05 | **URL:** https://github.com/scverse/scvi-tools/pull/3374

Backport PR #3373: fix: Perplexity calculation in Amortized LDA

## #3372: Backport PR #3371 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3372 | **Last activity:** 2026-12-15T01:06:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3372

Backport PR #3371: docs: automated update of tutorials

## #3375: Backport PR #3369 on branch 1.3.x (feat: added posterior predictive samples batch projection)
**PR:** #3375 | **Last activity:** 2026-12-15T01:06:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-05 | **URL:** https://github.com/scverse/scvi-tools/pull/3375

Backport PR #3369: feat: added posterior predictive samples batch projection

## #3366: Backport PR #3365 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3366 | **Last activity:** 2026-12-15T01:06:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-03 | **URL:** https://github.com/scverse/scvi-tools/pull/3366

Backport PR #3365: [pre-commit.ci] pre-commit autoupdate

## #3367: Backport PR #3363 on branch 1.3.x (docs: add references in docs to new preprocessing tutorial)
**PR:** #3367 | **Last activity:** 2026-12-15T01:06:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-03 | **URL:** https://github.com/scverse/scvi-tools/pull/3367

Backport PR #3363: docs: add references in docs to new preprocessing tutorial

## #3361: Backport PR #3360 on branch 1.3.x (fix: change None column to "None" in IG single modality)
**PR:** #3361 | **Last activity:** 2026-12-15T01:06:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-29 | **URL:** https://github.com/scverse/scvi-tools/pull/3361

Backport PR #3360: fix: change None column to "None" in IG single modality

## #3357: Backport PR #3356 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3357 | **Last activity:** 2026-12-15T01:05:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-27 | **URL:** https://github.com/scverse/scvi-tools/pull/3357

Backport PR #3356: [pre-commit.ci] pre-commit autoupdate

## #3368: Backport PR #3350 on branch 1.3.x (feat: Nathan niche vi)
**PR:** #3368 | **Last activity:** 2026-12-15T01:05:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-03 | **URL:** https://github.com/scverse/scvi-tools/pull/3368

Backport PR #3350: feat: Nathan niche vi

## #3348: Backport PR #3346 on branch 1.3.x (docs: update docs with correct tutorial refs)
**PR:** #3348 | **Last activity:** 2026-12-15T01:05:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3348

Backport PR #3346: docs: update docs with correct tutorial refs

## #3345: Backport PR #3343 on branch 1.3.x (ci: make the tests of macos & windows work)
**PR:** #3345 | **Last activity:** 2026-12-15T01:05:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-22 | **Labels:** internet tests, windows tests, macos tests | **URL:** https://github.com/scverse/scvi-tools/pull/3345

Backport PR #3343: ci: make the tests of macos & windows work

## #3354: Backport PR #3341 on branch 1.3.x (fix: getting protein probabilities in multivi)
**PR:** #3354 | **Last activity:** 2026-12-15T01:05:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-25 | **Labels:** multivi | **URL:** https://github.com/scverse/scvi-tools/pull/3354

Backport PR #3341: fix: getting protein probabilities in multivi

## #3351: Backport PR #3339 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3351 | **Last activity:** 2026-12-15T01:05:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-25 | **URL:** https://github.com/scverse/scvi-tools/pull/3351

Backport PR #3339: [pre-commit.ci] pre-commit autoupdate

## #3338: Backport PR #3337 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3338 | **Last activity:** 2026-12-15T01:04:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3338

Backport PR #3337: docs: automated update of tutorials

## #3340: Backport PR #3336 on branch 1.3.x (docs: add missing descriptions and tags to new tutorials)
**PR:** #3340 | **Last activity:** 2026-12-15T01:04:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-20 | **Labels:** tutorials | **URL:** https://github.com/scverse/scvi-tools/pull/3340

Backport PR #3336: add missing descriptions and tags to new tutorials

## #3334: Backport PR #3333 on branch 1.3.x (docs: update docs use cases with correct installations)
**PR:** #3334 | **Last activity:** 2026-12-15T01:04:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/3334

Backport PR #3333: docs: update docs use cases with correct installations

## #3332: Backport PR #3331 on branch 1.3.x (ci: update bug of installation with custom dataloder)
**PR:** #3332 | **Last activity:** 2026-12-15T01:04:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-15 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3332

Backport PR #3331: update bug of installation with custom dataloder

## #3330: Backport PR #3328 on branch 1.3.x (ci: Ensure that compatible bionty version is installed)
**PR:** #3330 | **Last activity:** 2026-12-15T01:04:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-15 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3330

Backport PR #3328: Ensure that compatible bionty version is installed

## #3327: Backport PR #3326 on branch 1.3.x (fix: Remove collection.load() from MappedCollectionDataModule)
**PR:** #3327 | **Last activity:** 2026-12-15T01:04:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-14 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3327

Backport PR #3326: Remove collection.load() from MappedCollectionDataModule

## #3358: Backport PR #3324 on branch 1.3.x (fix: mrvi - change self.adata to just adata inside the function compute local statistics)
**PR:** #3358 | **Last activity:** 2026-12-15T01:03:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-28 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3358

Backport PR #3324: fix: mrvi - change self.adata to just adata inside the function compute local statistics

## #3316: Backport PR #3315 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3316 | **Last activity:** 2026-12-15T01:03:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-13 | **URL:** https://github.com/scverse/scvi-tools/pull/3316

Backport PR #3315: docs: automated update of tutorials

## #3311: Backport PR #3310 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3311 | **Last activity:** 2026-12-15T01:03:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-13 | **URL:** https://github.com/scverse/scvi-tools/pull/3311

Backport PR #3310: [pre-commit.ci] pre-commit autoupdate

## #3312: Backport PR #3309 on branch 1.3.x (ci: remove Jax version constraint)
**PR:** #3312 | **Last activity:** 2026-12-15T01:03:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-13 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3312

Backport PR #3309: ci: remove Jax version constraint

## #3306: Backport PR #3305 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3306 | **Last activity:** 2026-12-15T01:03:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3306

Backport PR #3305: [pre-commit.ci] pre-commit autoupdate

## #3497: Backport PR #3304 on branch 1.3.x (refactor: implement MrVI in PyTorch)
**PR:** #3497 | **Last activity:** 2026-12-15T01:03:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-09-03 | **Labels:** custom_dataloader, optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3497

Backport PR #3304: refactor: implement MrVI in PyTorch

## #3302: Backport PR #3300 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3302 | **Last activity:** 2026-12-15T01:02:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-04-29 | **URL:** https://github.com/scverse/scvi-tools/pull/3302

Backport PR #3300: [pre-commit.ci] pre-commit autoupdate

## #3298: Backport PR #3297 on branch 1.3.x (fix: removed verbose from ReduceLROnPlateau to meet new torch version needs)
**PR:** #3298 | **Last activity:** 2026-12-15T01:02:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-04-24 | **URL:** https://github.com/scverse/scvi-tools/pull/3298

Backport PR #3297: fix: removed verbose from ReduceLROnPlateau to meet new torch version needs

## #3301: Backport PR #3294 on branch 1.3.x (feat: Linear SCVI adata minifiction)
**PR:** #3301 | **Last activity:** 2026-12-15T01:02:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-04-29 | **URL:** https://github.com/scverse/scvi-tools/pull/3301

Backport PR #3294: feat: Linear SCVI adata minifiction

## #3293: Backport PR #3292 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3293 | **Last activity:** 2026-12-15T01:02:25Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-04-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3293

Backport PR #3292: [pre-commit.ci] pre-commit autoupdate

## #3291: Backport PR #3290 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3291 | **Last activity:** 2026-12-15T01:02:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-04-20 | **URL:** https://github.com/scverse/scvi-tools/pull/3291

Backport PR #3290: [pre-commit.ci] pre-commit autoupdate

## #3288: Backport PR #3286 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3288 | **Last activity:** 2026-12-15T01:02:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-04-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3288

Backport PR #3286: [pre-commit.ci] pre-commit autoupdate

## #3285: Backport PR #3284 on branch 1.3.x (fix: bring back cellxgene-census to pyproject under tag "file_sharing")
**PR:** #3285 | **Last activity:** 2026-12-15T01:01:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-04-07 | **Labels:** internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3285

Backport PR #3284: fix: bring back cellxgene-census to pyproject under tag "file_sharing"

## #3281: Backport PR #3280 on branch 1.3.x (fix: changed the tqdm to track with a silent option in all models)
**PR:** #3281 | **Last activity:** 2026-12-15T01:01:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-04-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3281

Backport PR #3280: fix: changed the tqdm to track with a silent option in all models

## #3279: Backport PR #3277 on branch 1.3.x (feat: extra_payload_autotune flag)
**PR:** #3279 | **Last activity:** 2026-12-15T01:01:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-04-01 | **Labels:** autotune | **URL:** https://github.com/scverse/scvi-tools/pull/3279

Backport PR #3277: feat: extra_payload_autotune flag

## #3329: Backport PR #3276 on branch 1.3.x (docs: tutorial index page with filterable list)
**PR:** #3329 | **Last activity:** 2026-12-15T01:01:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/3329

Backport PR #3276: tutorial index page with filterable list

## #3275: Backport PR #3274 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3275 | **Last activity:** 2026-12-15T01:01:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-25 | **URL:** https://github.com/scverse/scvi-tools/pull/3275

Backport PR #3274: [pre-commit.ci] pre-commit autoupdate

## #3270: Backport PR #3269 on branch 1.3.x (feat: Add use_observed_lib_size to scvi/scanvi)
**PR:** #3270 | **Last activity:** 2026-12-15T01:01:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-24 | **URL:** https://github.com/scverse/scvi-tools/pull/3270

Backport PR #3269: feat: Add use_observed_lib_size to scvi/scanvi

## #3271: Backport PR #3264 on branch 1.3.x (fix: update IG for multimodal)
**PR:** #3271 | **Last activity:** 2026-12-15T01:00:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-24 | **URL:** https://github.com/scverse/scvi-tools/pull/3271

Backport PR #3264: fix: update IG for multimodal

## #3272: Backport PR #3262 on branch 1.3.x (feat: early stopping with kl warm up wait steps)
**PR:** #3272 | **Last activity:** 2026-12-15T01:00:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-24 | **URL:** https://github.com/scverse/scvi-tools/pull/3272

Backport PR #3262: feat: early stopping with kl warm up wait steps

## #3314: Backport PR #3259 on branch 1.3.x (feat: TotalANVI model updated)
**PR:** #3314 | **Last activity:** 2026-12-15T01:00:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-13 | **URL:** https://github.com/scverse/scvi-tools/pull/3314

Backport PR #3259: feat: TotalANVI model updated

## #3261: Backport PR #3257 on branch 1.3.x (docs: general fixes to docs + expose SHAP params)
**PR:** #3261 | **Last activity:** 2026-12-15T01:00:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3261

Backport PR #3257: docs: general fixes to docs + expose SHAP params

## #3258: Backport PR #3256 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3258 | **Last activity:** 2026-12-15T01:00:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3258

Backport PR #3256: [pre-commit.ci] pre-commit autoupdate

## #3260: Backport PR #3255 on branch 1.3.x (fix: sysVI get normalzied expression fix)
**PR:** #3260 | **Last activity:** 2026-12-15T01:00:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3260

Backport PR #3255: fix: sysVI get normalzied expression fix

## #3254: Backport PR #3249 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3254 | **Last activity:** 2026-12-15T00:59:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-17 | **URL:** https://github.com/scverse/scvi-tools/pull/3254

Backport PR #3249: docs: automated update of tutorials

## #3250: Backport PR #3248 on branch 1.3.x (fix: fix with es bug for semisupervised data splitter)
**PR:** #3250 | **Last activity:** 2026-12-15T00:59:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-13 | **URL:** https://github.com/scverse/scvi-tools/pull/3250

Backport PR #3248: fix: fix with es bug for semisupervised data splitter

## #3376: Backport PR #3247 on branch 1.3.x (feat: added python 3.13 support)
**PR:** #3376 | **Last activity:** 2026-12-15T00:59:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-06-05 | **URL:** https://github.com/scverse/scvi-tools/pull/3376

Backport PR #3247: feat: added python 3.13 support

## #3273: Backport PR #3246 on branch 1.3.x (feat: TQDM to transform_batch for loop & Update to WIS AWS S3)
**PR:** #3273 | **Last activity:** 2026-12-15T00:59:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-24 | **Labels:** private tests | **URL:** https://github.com/scverse/scvi-tools/pull/3273

Backport PR #3246: feat: TQDM to transform_batch for loop & Update to WIS AWS S3

## #3245: Backport PR #3244 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3245 | **Last activity:** 2026-12-15T00:59:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-11 | **URL:** https://github.com/scverse/scvi-tools/pull/3245

Backport PR #3244: [pre-commit.ci] pre-commit autoupdate

## #3242: Backport PR #3238 on branch 1.3.x (feat: get_norm function property)
**PR:** #3242 | **Last activity:** 2026-12-15T00:59:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3242

Backport PR #3238: feat: get_norm function property

## #3239: Backport PR #3237 on branch 1.3.x (feat: supervised module class to be used with semisupervised models.)
**PR:** #3239 | **Last activity:** 2026-12-15T00:58:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-05 | **URL:** https://github.com/scverse/scvi-tools/pull/3239

Backport PR #3237: feat: supervised module class to be used with semisupervised models.

## #3236: Backport PR #3235 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3236 | **Last activity:** 2026-12-15T00:58:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3236

Backport PR #3235: docs: automated update of tutorials

## #3234: Backport PR #3233 on branch 1.3.x (docs: general updates)
**PR:** #3234 | **Last activity:** 2026-12-15T00:58:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3234

Backport PR #3233: docs: general updates

## #3241: Backport PR #3231 on branch 1.3.x (Update Decipher docs)
**PR:** #3241 | **Last activity:** 2026-12-15T00:58:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-06 | **URL:** https://github.com/scverse/scvi-tools/pull/3241

Backport PR #3231: Update Decipher docs

## #3232: Backport PR #3229 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3232 | **Last activity:** 2026-12-15T00:58:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3232

Backport PR #3229: [pre-commit.ci] pre-commit autoupdate

## #3227: Backport PR #3226 on branch 1.3.x (feat: check for early stopping with validaiton size==0)
**PR:** #3227 | **Last activity:** 2026-12-15T00:58:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-02 | **URL:** https://github.com/scverse/scvi-tools/pull/3227

Backport PR #3226: feat: check for early stopping with validaiton size==0

## #3221: Backport PR #3220 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3221 | **Last activity:** 2026-12-15T00:57:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/3221

Backport PR #3220: docs: automated update of tutorials

## #3215: Backport PR #3214 on branch 1.3.x (docs: general updates to docs and tests)
**PR:** #3215 | **Last activity:** 2026-12-15T00:57:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3215

Backport PR #3214: docs: general updates to docs and tests

## #3211: Backport PR #3210 on branch 1.3.x (docs: automated update of tutorials)
**PR:** #3211 | **Last activity:** 2026-12-15T00:57:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-25 | **URL:** https://github.com/scverse/scvi-tools/pull/3211

Backport PR #3210: docs: automated update of tutorials

## #3207: Backport PR #3206 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3207 | **Last activity:** 2026-12-15T00:57:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-25 | **URL:** https://github.com/scverse/scvi-tools/pull/3207

Backport PR #3206: [pre-commit.ci] pre-commit autoupdate

## #3212: Backport PR #3204 on branch 1.3.x (docs: SysVI docs)
**PR:** #3212 | **Last activity:** 2026-12-15T00:57:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-25 | **URL:** https://github.com/scverse/scvi-tools/pull/3212

Backport PR #3204: docs: SysVI docs

## #3217: Backport PR #3203 on branch 1.3.x (feat: Add generic support for Vamp and MoG prior)
**PR:** #3217 | **Last activity:** 2026-12-15T00:57:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3217

Backport PR #3203: feat: Add generic support for Vamp and MoG prior

## #3218: Backport PR #3200 on branch 1.3.x (docs: Adding common use cases)
**PR:** #3218 | **Last activity:** 2026-12-15T00:56:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/3218

Backport PR #3200: docs: Adding common use cases

## #3199: Backport PR #3195 on branch 1.3.x (feat: SysVI for cycle consistency loss and VampPrior.)
**PR:** #3199 | **Last activity:** 2026-12-15T00:56:44Z
**State:** closed | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3199

Backport PR #3195: feat: SysVI for cycle consistency loss and VampPrior.

## #3216: Backport PR #3193 on branch 1.3.x (Support of dask arrays in AnnTorchDataset.)
**PR:** #3216 | **Last activity:** 2026-12-15T00:56:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/3216

Backport PR #3193: Support of dask arrays in AnnTorchDataset.

## #3191: Backport PR #3190 on branch 1.2.x (test: fixed several tests full path to load and save models)
**PR:** #3191 | **Last activity:** 2026-12-15T00:56:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-17 | **URL:** https://github.com/scverse/scvi-tools/pull/3191

Backport PR #3190: test: fixed several tests full path to load and save models

## #3202: Backport PR #3189 on branch 1.2.x (fix: MrVI MixtureSameFamily log probability fixed)
**PR:** #3202 | **Last activity:** 2026-12-15T00:56:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-23 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3202

Backport PR #3189: fix: MrVI MixtureSameFamily log probability fixed

## #3185: Backport PR #3184 on branch 1.2.x (ci: upper bound jax version due to mrvi slowdown)
**PR:** #3185 | **Last activity:** 2026-12-15T00:56:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3185

Backport PR #3184: ci: upper bound jax version due to mrvi slowdown

## #3182: Backport PR #3181 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3182 | **Last activity:** 2026-12-15T00:55:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-11 | **URL:** https://github.com/scverse/scvi-tools/pull/3182

Backport PR #3181: [pre-commit.ci] pre-commit autoupdate

## #3174: Backport PR #3173 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3174 | **Last activity:** 2026-12-15T00:55:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-03 | **URL:** https://github.com/scverse/scvi-tools/pull/3174

Backport PR #3173: [pre-commit.ci] pre-commit autoupdate

## #3219: Backport PR #3168 on branch 1.3.x (feat: scib-autotune)
**PR:** #3219 | **Last activity:** 2026-12-15T00:55:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/3219

Backport PR #3168: feat: scib-autotune

## #3167: Backport PR #3165 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3167 | **Last activity:** 2026-12-15T00:55:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-28 | **URL:** https://github.com/scverse/scvi-tools/pull/3167

Backport PR #3165: [pre-commit.ci] pre-commit autoupdate

## #3222: Backport PR #3164 on branch 1.3.x (feat: SemiSupervised Training Mixin class)
**PR:** #3222 | **Last activity:** 2026-12-15T00:55:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/3222

Backport PR #3164: feat: SemiSupervised Training Mixin class

## #3162: Backport PR #3161 on branch 1.2.x (ci: ray_tune version update)
**PR:** #3162 | **Last activity:** 2026-12-15T00:55:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3162

Backport PR #3161: ci: ray_tune version update

## #3158: Backport PR #3157 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3158 | **Last activity:** 2026-12-15T00:54:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-21 | **URL:** https://github.com/scverse/scvi-tools/pull/3158

Backport PR #3157: [pre-commit.ci] pre-commit autoupdate

## #3153: Backport PR #3152 on branch 1.2.x (docs: update totlavi tutorial with additional pre filtering information)
**PR:** #3153 | **Last activity:** 2026-12-15T00:54:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-15 | **URL:** https://github.com/scverse/scvi-tools/pull/3153

Backport PR #3152: docs: update totlavi tutorial with additional pre filtering information

## #3151: Backport PR #3150 on branch 1.2.x (test: fix the genomepy bug)
**PR:** #3151 | **Last activity:** 2026-12-15T00:54:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3151

Backport PR #3150: test: fix the genomepy bug

## #3148: Backport PR #3147 on branch 1.2.x (docs: update RTD for docker links)
**PR:** #3148 | **Last activity:** 2026-12-15T00:54:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3148

Backport PR #3147: docs: update RTD for docker links

## #3149: Backport PR #3143 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3149 | **Last activity:** 2026-12-15T00:54:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3149

Backport PR #3143: [pre-commit.ci] pre-commit autoupdate

## #3140: Backport PR #3132 on branch 1.2.x (feat: Improve speed for transfer fields if using many categories.)
**PR:** #3140 | **Last activity:** 2026-12-15T00:54:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3140

Backport PR #3132: feat: Improve speed for transfer fields if using many categories.

## #3127: Backport PR #3126 on branch 1.2.x (misc: Fix the batch size warning in case of small last batch when using external indices)
**PR:** #3127 | **Last activity:** 2026-12-15T00:53:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-07 | **URL:** https://github.com/scverse/scvi-tools/pull/3127

Backport PR #3126: misc: Fix the batch size warning in case of small last batch when using external indices

## #3124: Backport PR #3122 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3124 | **Last activity:** 2026-12-15T00:53:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-07 | **URL:** https://github.com/scverse/scvi-tools/pull/3124

Backport PR #3122: [pre-commit.ci] pre-commit autoupdate

## #3119: Backport PR #3118 on branch 1.2.x (build: move pooch to dependencies decorator)
**PR:** #3119 | **Last activity:** 2026-12-15T00:53:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-01-01 | **Labels:** internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3119

Backport PR #3118: build: move pooch to dependencies decorator

## #3114: Backport PR #3113 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3114 | **Last activity:** 2026-12-15T00:53:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3114

Backport PR #3113: [pre-commit.ci] pre-commit autoupdate

## #3112: Backport PR #3111 on branch 1.2.x (test: Fix slow tests)
**PR:** #3112 | **Last activity:** 2026-12-15T00:53:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3112

Backport PR #3111: test: Fix slow tests

## #3099: Backport PR #3098 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3099 | **Last activity:** 2026-12-15T00:53:05Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-16 | **URL:** https://github.com/scverse/scvi-tools/pull/3099

Backport PR #3098: [pre-commit.ci] pre-commit autoupdate

## #3096: Backport PR #3095 on branch 1.2.x (fix: Explicity use weights_only=False in torch.load functions)
**PR:** #3096 | **Last activity:** 2026-12-15T00:52:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-16 | **URL:** https://github.com/scverse/scvi-tools/pull/3096

Backport PR #3095: fix: Explicity use weights_only=False in torch.load functions

## #3087: Backport PR #3086 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3087 | **Last activity:** 2026-12-15T00:52:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-10 | **URL:** https://github.com/scverse/scvi-tools/pull/3087

Backport PR #3086: [pre-commit.ci] pre-commit autoupdate

## #3088: Backport PR #3085 on branch 1.2.x (misc: Address AnnData >= 0.11 deprecation warnings)
**PR:** #3088 | **Last activity:** 2026-12-15T00:52:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-11 | **URL:** https://github.com/scverse/scvi-tools/pull/3088

Backport PR #3085: misc: Address AnnData >= 0.11 deprecation warnings

## #3084: Backport PR #3082 on branch 1.2.x (ci: Add optional and internet tests)
**PR:** #3084 | **Last activity:** 2026-12-15T00:52:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2024-12-09 | **Labels:** cuda tests, private tests, optional tests, internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3084

Backport PR #3082: ci: Add optional and internet tests

**@ori-kron-wis:** private tests are failing (aka hugging face tests) cause only main branch can run them (and it was ok there)

## #3076: Backport PR #3075 on branch 1.2.x (Docs: Update YosefLab link)
**PR:** #3076 | **Last activity:** 2026-12-15T00:52:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3076

Backport PR #3075: Docs: Update YosefLab link

## #3074: Backport PR #3073 on branch 1.2.x (docs: automated update of tutorials)
**PR:** #3074 | **Last activity:** 2026-12-15T00:52:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-04 | **Labels:** releases | **URL:** https://github.com/scverse/scvi-tools/pull/3074

Backport PR #3073: docs: automated update of tutorials

## #3072: Backport PR #3071 on branch 1.2.x (docs: Update methylvi tutorial link)
**PR:** #3072 | **Last activity:** 2026-12-15T00:51:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3072

Backport PR #3071: docs: Update methylvi tutorial link

## #3068: Backport PR #3067 on branch 1.2.x (fix: CUDA Minified Tests following refactoring)
**PR:** #3068 | **Last activity:** 2026-12-15T00:51:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-04 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3068

Backport PR #3067: fix: CUDA Minified Tests following refactoring

## #3228: Backport PR #3066 on branch 1.3.x (feat(external): implement METHLYANVI for scBS-seq data)
**PR:** #3228 | **Last activity:** 2026-12-15T00:51:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-03-03 | **URL:** https://github.com/scverse/scvi-tools/pull/3228

Backport PR #3066: feat(external): implement METHLYANVI for scBS-seq data

## #3065: Backport PR #3064 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3065 | **Last activity:** 2026-12-15T00:51:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-02 | **URL:** https://github.com/scverse/scvi-tools/pull/3065

Backport PR #3064: [pre-commit.ci] pre-commit autoupdate

## #3063: Backport PR #3062 on branch 1.2.x (bug: Fix bad tutorial link)
**PR:** #3063 | **Last activity:** 2026-12-15T00:51:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3063

Backport PR #3062: bug: Fix bad tutorial link

## #3077: Backport PR #3061 on branch 1.2.x (feat: Support for minification in totalVI)
**PR:** #3077 | **Last activity:** 2026-12-15T00:51:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-04 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3077

Backport PR #3061: feat: Support for minification in totalVI

## #3059: Backport PR #3058 on branch 1.2.x (fix: gimVI mini batch append on CPU first)
**PR:** #3059 | **Last activity:** 2026-12-15T00:50:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-11-29 | **URL:** https://github.com/scverse/scvi-tools/pull/3059

Backport PR #3058: fix: gimVI mini batch append on CPU first

## #3049: Backport PR #3045 on branch 1.2.x (feat(external): adding batch_key and labels_key)
**PR:** #3049 | **Last activity:** 2026-12-15T00:50:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-11-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3049

Backport PR #3045: feat(external): adding batch_key and labels_key

## #3050: Backport PR #3044 on branch 1.2.x (feat: Add variance to ZINB model)
**PR:** #3050 | **Last activity:** 2026-12-15T00:50:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-11-20 | **URL:** https://github.com/scverse/scvi-tools/pull/3050

Backport PR #3044: feat: Add variance to ZINB model

## #3043: Backport PR #3042 on branch 1.2.x (docs: fix RTD source links)
**PR:** #3043 | **Last activity:** 2026-12-15T00:50:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-11-13 | **URL:** https://github.com/scverse/scvi-tools/pull/3043

Backport PR #3042: docs: fix RTD source links

## #3107: Backport PR #3038 on branch 1.2.x (feat: Mudata support for MultiVI)
**PR:** #3107 | **Last activity:** 2026-12-15T00:50:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-12-22 | **Labels:** multivi | **URL:** https://github.com/scverse/scvi-tools/pull/3107

Backport PR #3038: feat: Mudata support for MultiVI

## #3041: Backport PR #3037 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3041 | **Last activity:** 2026-12-15T00:50:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-11-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3041

Backport PR #3037: [pre-commit.ci] pre-commit autoupdate

## #3048: Backport PR #3036 on branch 1.2.x (fix(train): in case of last batch <=2, move to validation if possible)
**PR:** #3048 | **Last activity:** 2026-12-15T00:49:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-11-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3048

Backport PR #3036: fix(train): in case of last batch <=2, move to validation if possible

## #3034: Backport PR #3033 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3034 | **Last activity:** 2026-12-15T00:49:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-10-30 | **URL:** https://github.com/scverse/scvi-tools/pull/3034

Backport PR #3033: [pre-commit.ci] pre-commit autoupdate

## #3040: Backport PR #3030 on branch 1.2.x (Update _base_components.py)
**PR:** #3040 | **Last activity:** 2026-12-15T00:49:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-11-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3040

Backport PR #3030: Update _base_components.py

## #3027: Backport PR #3026 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3027 | **Last activity:** 2026-12-15T00:49:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-10-21 | **URL:** https://github.com/scverse/scvi-tools/pull/3027

Backport PR #3026: [pre-commit.ci] pre-commit autoupdate

## #3025: Backport PR #3024 on branch 1.2.x ((ci) (test) Updated CUDA test yaml file)
**PR:** #3025 | **Last activity:** 2026-12-15T00:49:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-10-20 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3025

Backport PR #3024: (ci) (test) Updated CUDA test yaml file

## #3016: Backport PR #3014 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3016 | **Last activity:** 2026-12-15T00:49:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-10-15 | **URL:** https://github.com/scverse/scvi-tools/pull/3016

Backport PR #3014: [pre-commit.ci] pre-commit autoupdate

## #3012: Backport PR #3010 on branch 1.3.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3012 | **Last activity:** 2026-12-15T00:48:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-10-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3012

Backport PR #3010: [pre-commit.ci] pre-commit autoupdate

## #3011: Backport PR #3010 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3011 | **Last activity:** 2026-12-15T00:48:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-10-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3011

Backport PR #3010: [pre-commit.ci] pre-commit autoupdate

## #3009: Backport PR #3007 on branch 1.2.x (Change outlier detection for MRVI to ball admissibility calculation)
**PR:** #3009 | **Last activity:** 2026-12-15T00:48:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-10-02 | **URL:** https://github.com/scverse/scvi-tools/pull/3009

Backport PR #3007: Change outlier detection for MRVI to ball admissibility calculation

## #3006: Backport PR #3005 on branch 1.2.x (docs: automated update of tutorials)
**PR:** #3006 | **Last activity:** 2026-12-15T00:48:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-10-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3006

Backport PR #3005: docs: automated update of tutorials

## #3004: Backport PR #3003 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #3004 | **Last activity:** 2026-12-15T00:48:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-10-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3004

Backport PR #3003: [pre-commit.ci] pre-commit autoupdate

## #3002: Backport PR #3000 on branch 1.2.x (Update pyproject.toml)
**PR:** #3002 | **Last activity:** 2026-12-15T00:48:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-09-30 | **URL:** https://github.com/scverse/scvi-tools/pull/3002

Backport PR #3000: Update pyproject.toml

## #3001: Backport PR #2999 on branch 1.2.x (Fix warning for DA function in MrVI)
**PR:** #3001 | **Last activity:** 2026-12-15T00:47:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-09-30 | **URL:** https://github.com/scverse/scvi-tools/pull/3001

Backport PR #2999: Fix warning for DA function in MrVI

## #2997: Backport PR #2996 on branch 1.2.x (docs: automated update of tutorials)
**PR:** #2997 | **Last activity:** 2026-12-15T00:47:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-09-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2997

Backport PR #2996: docs: automated update of tutorials

## #2995: Backport PR #2991 on branch 1.2.x (release: updated v1.2.0 and RTD for py312)
**PR:** #2995 | **Last activity:** 2026-12-15T00:47:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-09-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2995

Backport PR #2991: release: updated v1.2.0 and RTD for py312

## #2990: Backport PR #2989 on branch 1.2.x (Update pyproject.toml)
**PR:** #2990 | **Last activity:** 2026-12-15T00:47:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-09-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2990

Backport PR #2989: Update pyproject.toml

## #2988: Backport PR #2987 on branch 1.2.x (test: update the resolution test workflow)
**PR:** #2988 | **Last activity:** 2026-12-15T00:47:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-09-22 | **Labels:** resolution tests | **URL:** https://github.com/scverse/scvi-tools/pull/2988

Backport PR #2987: test: update the resolution test workflow

## #2984: Backport PR #2982 on branch 1.2.x (test: Fix hugging face create repo test which was failing)
**PR:** #2984 | **Last activity:** 2026-12-15T00:47:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2024-09-20 | **Labels:** private tests | **URL:** https://github.com/scverse/scvi-tools/pull/2984

Backport PR #2982: test: Fix hugging face create repo test which was failing

**@ori-kron-wis:** the private test (HF connection) did not pass for this backport due to AWS secret user restrictions

## #2972: Backport PR #2970 on branch 1.2.x (Drop Python 3.9)
**PR:** #2972 | **Last activity:** 2026-12-15T00:46:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-09-16 | **URL:** https://github.com/scverse/scvi-tools/pull/2972

Backport PR #2970: Drop Python 3.9

## #2962: Backport PR #2961 on branch 1.2.x (Remove dependency anndata 0.10.8)
**PR:** #2962 | **Last activity:** 2026-12-15T00:46:45Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-09-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2962

Backport PR #2961: Remove dependency anndata 0.10.8

## #2986: Backport PR #2960 on branch 1.2.x (docs: Counterfactual prediction user guide)
**PR:** #2986 | **Last activity:** 2026-12-15T00:46:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-09-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2986

Backport PR #2960: docs: Counterfactual prediction user guide

## #2954: Backport PR #2951 on branch 1.2.x (fix(model) check duplicated gene in celltype marker table)
**PR:** #2954 | **Last activity:** 2026-12-15T00:46:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-08-29 | **Labels:** P0 | **URL:** https://github.com/scverse/scvi-tools/pull/2954

Backport PR #2951: fix(model) check duplicated gene in celltype marker table

## #2950: Backport PR #2948 on branch 1.2.x (added the future annotations import for many models functions)
**PR:** #2950 | **Last activity:** 2026-12-15T00:46:15Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-08-28 | **URL:** https://github.com/scverse/scvi-tools/pull/2950

Backport PR #2948: added the future annotations import for many models functions

## #2943: Backport PR #2938 on branch 1.2.x (Error in scanvi_ref multiclass accuracy calculation)
**PR:** #2943 | **Last activity:** 2026-12-15T00:46:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-08-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2943

Backport PR #2938: Error in scanvi_ref multiclass accuracy calculation

## #2964: Backport PR #2936 on branch 1.2.x (feat(train) Add support for categorial covariates in scArches)
**PR:** #2964 | **Last activity:** 2026-12-15T00:45:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-09-09 | **Labels:** P1 | **URL:** https://github.com/scverse/scvi-tools/pull/2964

Backport PR #2936: feat(train) Add support for categorial covariates in scArches

## #3318: Backport PR #2932 on branch 1.3.x (feat: Custom dataloader registry support)
**PR:** #3318 | **Last activity:** 2026-12-15T00:45:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2025-05-13 | **Labels:** custom_dataloader | **URL:** https://github.com/scverse/scvi-tools/pull/3318

Backport PR #2932: Custom dataloader registry support

## #2927: Backport PR #2926 on branch 1.2.x (Enable option to drop last batch.)
**PR:** #2927 | **Last activity:** 2026-12-15T00:45:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-08-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2927

Backport PR #2926: Enable option to drop last batch.

## #2919: Backport PR #2915 on branch 1.2.x (fix(model) get_normalized_expression support)
**PR:** #2919 | **Last activity:** 2026-12-15T00:45:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-07-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2919

Backport PR #2915: fix(model) get_normalized_expression support

## #2922: Backport PR #2905 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #2922 | **Last activity:** 2026-12-15T00:45:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-07-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2922

Backport PR #2905: [pre-commit.ci] pre-commit autoupdate

## #3060: Backport PR #2883 on branch 1.2.x (refactor(model): refactor out common minified mode methods)
**PR:** #3060 | **Last activity:** 2026-12-15T00:45:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-11-29 | **URL:** https://github.com/scverse/scvi-tools/pull/3060

Backport PR #2883: refactor(model): refactor out common minified mode methods

## #2920: Backport PR #2867 on branch 1.2.x (fix(module): address shape mismatch for scanvae loss n_samples)
**PR:** #2920 | **Last activity:** 2026-12-15T00:44:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-07-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2920

Backport PR #2867: fix(module): address shape mismatch for scanvae loss n_samples

## #2862: Backport PR #2861 on branch 1.1.x (release: bump version to 1.1.4)
**PR:** #2862 | **Last activity:** 2026-12-15T00:44:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2862

Backport PR #2861: release: bump version to 1.1.4

## #2855: Backport PR #2854 on branch 1.1.x (feat: add support for scipy 1.14.0)
**PR:** #2855 | **Last activity:** 2026-12-15T00:44:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2855

Backport PR #2854: feat: add support for scipy 1.14.0

## #2844: Backport PR #2843 on branch 1.2.x (build: upper bound numpy 2.0)
**PR:** #2844 | **Last activity:** 2026-12-15T00:44:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-06-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2844

Backport PR #2843: build: upper bound numpy 2.0

## #2832: Backport PR #2831 on branch 1.2.x (feat(autotune): add support for ray 2.24)
**PR:** #2832 | **Last activity:** 2026-12-15T00:44:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-06-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2832

Backport PR #2831: feat(autotune): add support for ray 2.24

## #2829: Backport PR #2828 on branch 1.2.x (fix(external): add save load mrvi tests and fix pickling)
**PR:** #2829 | **Last activity:** 2026-12-15T00:44:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-06-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2829

Backport PR #2828: fix(external): add save load mrvi tests and fix pickling

## #2825: Backport PR #2824 on branch 1.2.x (docs: remove left nav icons)
**PR:** #2825 | **Last activity:** 2026-12-15T00:43:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-06-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2825

Backport PR #2824: docs: remove left nav icons

## #2823: Backport PR #2822 on branch 1.2.x (refactor: remove unused file)
**PR:** #2823 | **Last activity:** 2026-12-15T00:43:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-06-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2823

Backport PR #2822: refactor: remove unused file

## #2817: Backport PR #2816 on branch 1.2.x (fix(dataloaders): sample without replacement for unlabeled obs)
**PR:** #2817 | **Last activity:** 2026-12-15T00:43:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2817

Backport PR #2816: fix(dataloaders): sample without replacement for unlabeled obs

## #2812: Backport PR #2809 on branch 1.2.x (docs: add census tutorial to index)
**PR:** #2812 | **Last activity:** 2026-12-15T00:43:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-28 | **URL:** https://github.com/scverse/scvi-tools/pull/2812

Backport PR #2809: docs: add census tutorial to index

## #2808: Backport PR #2807 on branch 1.2.x (build: remove torchmetrics upperbound)
**PR:** #2808 | **Last activity:** 2026-12-15T00:43:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-24 | **URL:** https://github.com/scverse/scvi-tools/pull/2808

Backport PR #2807: build: remove torchmetrics upperbound

## #2799: Backport PR #2798 on branch 1.2.x (ci: add pytest-pretty plugin, register custom marks)
**PR:** #2799 | **Last activity:** 2026-12-15T00:43:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2799

Backport PR #2798: ci: add pytest-pretty plugin, register custom marks

## #2797: Backport PR #2796 on branch 1.2.x (ci: mark mrvi tests as optional)
**PR:** #2797 | **Last activity:** 2026-12-15T00:42:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2797

Backport PR #2796: ci: mark mrvi tests as optional

## #2795: Backport PR #2787 on branch 1.2.x (feat(module): change base module to support jax device removal)
**PR:** #2795 | **Last activity:** 2026-12-15T00:42:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2795

Backport PR #2787: feat(module): change base module to support jax device removal

## #2794: Backport PR #2787 on branch 1.1.x (feat(module): change base module to support jax device removal)
**PR:** #2794 | **Last activity:** 2026-12-15T00:42:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2794

Backport PR #2787: feat(module): change base module to support jax device removal

## #2786: Backport PR #2783 on branch 1.2.x (build: upperbound on torchmetrics)
**PR:** #2786 | **Last activity:** 2026-12-15T00:42:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2786

Backport PR #2783: build: upperbound on torchmetrics

## #2801: Backport PR #2780 on branch 1.2.x (feat(model): add normal distribution support for scvi)
**PR:** #2801 | **Last activity:** 2026-12-15T00:42:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2801

Backport PR #2780: feat(model): add normal distribution support for scvi

## #2777: Backport PR #2776 on branch 1.2.x (docs: update tutorials head)
**PR:** #2777 | **Last activity:** 2026-12-15T00:42:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-06 | **URL:** https://github.com/scverse/scvi-tools/pull/2777

Backport PR #2776: docs: update tutorials head

## #2770: Backport PR #2769 on branch 1.2.x (feat(model): save mudata var names per modality)
**PR:** #2770 | **Last activity:** 2026-12-15T00:41:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2770

Backport PR #2769: feat(model): save mudata var names per modality

## #2766: Backport PR #2765 on branch 1.2.x (docs: update contributing guide)
**PR:** #2766 | **Last activity:** 2026-12-15T00:41:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2766

Backport PR #2765: docs: update contributing guide

## #2759: Backport PR #2758 on branch 1.2.x (ci: run tests on pr to any branch)
**PR:** #2759 | **Last activity:** 2026-12-15T00:41:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2759

Backport PR #2758: ci: run tests on pr to any branch

## #2791: Backport PR #2756 on branch 1.2.x (feat(external): add mrvi)
**PR:** #2791 | **Last activity:** 2026-12-15T00:41:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-05-10 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2791

Backport PR #2756: feat(external): add mrvi

## #2753: Backport PR #2751 on branch 1.2.x (build: remove explicit upperbounds for ray and lightning)
**PR:** #2753 | **Last activity:** 2026-12-15T00:41:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-23 | **URL:** https://github.com/scverse/scvi-tools/pull/2753

Backport PR #2751: build: remove explicit upperbounds for ray and lightning

## #2750: Backport PR #2749 on branch 1.2.x (refactor: rename data_module to datamodule)
**PR:** #2750 | **Last activity:** 2026-12-15T00:41:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-23 | **URL:** https://github.com/scverse/scvi-tools/pull/2750

Backport PR #2749: refactor: rename data_module to datamodule

## #2752: Backport PR #2748 on branch 1.2.x (feat(model): support custom dataloaders in vaemixin)
**PR:** #2752 | **Last activity:** 2026-12-15T00:40:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-23 | **URL:** https://github.com/scverse/scvi-tools/pull/2752

Backport PR #2748: feat(model): support custom dataloaders in vaemixin

## #2747: Backport PR #2745 on branch 1.2.x (docs: remove contrastive dataloader and splitter from api ref)
**PR:** #2747 | **Last activity:** 2026-12-15T00:40:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2747

Backport PR #2745: docs: remove contrastive dataloader and splitter from api ref

## #2746: Backport PR #2745 on branch 1.1.x (docs: remove contrastive dataloader and splitter from api ref)
**PR:** #2746 | **Last activity:** 2026-12-15T00:40:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2746

Backport PR #2745: docs: remove contrastive dataloader and splitter from api ref

## #2741: Backport PR #2739 on branch 1.2.x (feat(data): add explicit synthetic protein and region var names)
**PR:** #2741 | **Last activity:** 2026-12-15T00:40:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2741

Backport PR #2739: feat(data): add explicit synthetic protein and region var names

## #2732: Backport PR #2731 on branch 1.2.x (refactor(model): move base model utils to new files)
**PR:** #2732 | **Last activity:** 2026-12-15T00:40:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2732

Backport PR #2731: refactor(model): move base model utils to new files

## #2728: Backport PR #2727 on branch 1.2.x (build: remove criticism from optional deps)
**PR:** #2728 | **Last activity:** 2026-12-15T00:40:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2728

Backport PR #2727: build: remove criticism from optional deps

## #2725: Backport PR #2724 on branch 1.2.x (docs: remove velovi preprocess from api)
**PR:** #2725 | **Last activity:** 2026-12-15T00:39:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2725

Backport PR #2724: docs: remove velovi preprocess from api

## #2723: Backport PR #2721 on branch 1.2.x (fix(train): address typo in save checkpoint callback)
**PR:** #2723 | **Last activity:** 2026-12-15T00:39:45Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2723

Backport PR #2721: fix(train): address typo in save checkpoint callback

## #2722: Backport PR #2721 on branch 1.1.x (fix(train): address typo in save checkpoint callback)
**PR:** #2722 | **Last activity:** 2026-12-15T00:39:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2722

Backport PR #2721: fix(train): address typo in save checkpoint callback

## #2714: Backport PR #2713 on branch 1.2.x (docs: update readme)
**PR:** #2714 | **Last activity:** 2026-12-15T00:39:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2714

Backport PR #2713: docs: update readme

## #2715: Backport PR #2712 on branch 1.2.x (docs: update contributing and developer guides)
**PR:** #2715 | **Last activity:** 2026-12-15T00:39:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2715

Backport PR #2712: docs: update contributing and developer guides

## #2711: Backport PR #2710 on branch 1.2.x (chore: transition to src layout)
**PR:** #2711 | **Last activity:** 2026-12-15T00:39:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2711

Backport PR #2710: chore: transition to src layout

## #2708: Backport PR #2707 on branch 1.2.x (chore(misc): update github stars badge)
**PR:** #2708 | **Last activity:** 2026-12-15T00:38:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2708

Backport PR #2707: chore(misc): update github stars badge

## #2706: Backport PR #2704 on branch 1.2.x (chore(release): bump version to 1.1.3)
**PR:** #2706 | **Last activity:** 2026-12-15T00:38:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2706

Backport PR #2704: chore(release): bump version to 1.1.3

## #2705: Backport PR #2704 on branch 1.1.x (chore(release): bump version to 1.1.3)
**PR:** #2705 | **Last activity:** 2026-12-15T00:38:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2705

Backport PR #2704: chore(release): bump version to 1.1.3

## #2703: Backport PR #2702 on branch 1.2.x (chore(misc): add markdown lint and format)
**PR:** #2703 | **Last activity:** 2026-12-15T00:38:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2703

Backport PR #2702: chore(misc): add markdown lint and format

## #2699: Backport PR #2697 on branch 1.2.x (chore(external): add note and warning for solo predict breaking change)
**PR:** #2699 | **Last activity:** 2026-12-15T00:38:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2699

Backport PR #2697: chore(external): add note and warning for solo predict breaking change

## #2698: Backport PR #2697 on branch 1.1.x (chore(external): add note and warning for solo predict breaking change)
**PR:** #2698 | **Last activity:** 2026-12-15T00:38:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2698

Backport PR #2697: chore(external): add note and warning for solo predict breaking change

## #2718: Backport PR #2692 on branch 1.2.x (Add Beta-Binomial distribution for modeling scBS-seq data)
**PR:** #2718 | **Last activity:** 2026-12-15T00:37:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2718

Backport PR #2692: Add Beta-Binomial distribution for modeling scBS-seq data

## #2691: Backport PR #2689 on branch 1.2.x (fix(external): ensure solo soft predict returns probs)
**PR:** #2691 | **Last activity:** 2026-12-15T00:37:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2691

Backport PR #2689: fix(external): ensure solo soft predict returns probs

## #2690: Backport PR #2689 on branch 1.1.x (fix(external): ensure solo soft predict returns probs)
**PR:** #2690 | **Last activity:** 2026-12-15T00:37:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2690

Backport PR #2689: fix(external): ensure solo soft predict returns probs

## #2685: Backport PR #2684 on branch 1.2.x (chore(misc): update ruff pre-commit and address fixes)
**PR:** #2685 | **Last activity:** 2026-12-15T00:37:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-04 | **URL:** https://github.com/scverse/scvi-tools/pull/2685

Backport PR #2684: chore(misc): update ruff pre-commit and address fixes

## #2683: Backport PR #2681 on branch 1.2.x (chore(misc): update license for 2024)
**PR:** #2683 | **Last activity:** 2026-12-15T00:37:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-04 | **URL:** https://github.com/scverse/scvi-tools/pull/2683

Backport PR #2681: chore(misc): update license for 2024

## #2682: Backport PR #2681 on branch 1.1.x (chore(misc): update license for 2024)
**PR:** #2682 | **Last activity:** 2026-12-15T00:37:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-04 | **URL:** https://github.com/scverse/scvi-tools/pull/2682

Backport PR #2681: chore(misc): update license for 2024

## #2679: Backport PR #2678 on branch 1.2.x (chore(misc): upper bound ray to 2.11)
**PR:** #2679 | **Last activity:** 2026-12-15T00:36:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2679

Backport PR #2678: chore(misc): upper bound lightning to 2.11

## #2677: Backport PR #2676 on branch 1.2.x (chore(misc): upper bound lightning to 2.3)
**PR:** #2677 | **Last activity:** 2026-12-15T00:36:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2677

Backport PR #2676: chore(misc): upper bound lightning to 2.3

## #2674: Backport PR #2673 on branch 1.2.x (chore(train): deprecate savebeststate callback and save_best arg)
**PR:** #2674 | **Last activity:** 2026-12-15T00:36:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2674

Backport PR #2673: chore(train): deprecate savebeststate callback and save_best arg

## #2675: Backport PR #2672 on branch 1.2.x (feat(train): add load_best_on_end argument to save checkpoint)
**PR:** #2675 | **Last activity:** 2026-12-15T00:36:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-03 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2675

Backport PR #2672: feat(train): add load_best_on_end argument to save checkpoint

## #2670: Backport PR #2669 on branch 1.2.x (chore(misc): update direct dependencies)
**PR:** #2670 | **Last activity:** 2026-12-15T00:36:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2670

Backport PR #2669: chore(misc): update direct dependencies

## #2668: Backport PR #2666 on branch 1.2.x (chore(ci): rename prerelease worflow to resolutions)
**PR:** #2668 | **Last activity:** 2026-12-15T00:36:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-02 | **Labels:** resolution tests | **URL:** https://github.com/scverse/scvi-tools/pull/2668

Backport PR #2666: chore(ci): rename prerelease worflow to resolutions

## #2667: Backport PR #2666 on branch 1.1.x (chore(ci): rename prerelease worflow to resolutions)
**PR:** #2667 | **Last activity:** 2026-12-15T00:35:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-02 | **Labels:** resolution tests | **URL:** https://github.com/scverse/scvi-tools/pull/2667

Backport PR #2666: chore(ci): rename prerelease worflow to resolutions

## #2665: Backport PR #2663 on branch 1.2.x (chore(ci): add prerelease flag)
**PR:** #2665 | **Last activity:** 2026-12-15T00:35:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-02 | **Labels:** prerelease tests | **URL:** https://github.com/scverse/scvi-tools/pull/2665

Backport PR #2663: chore(ci): add prerelease flag

## #2664: Backport PR #2663 on branch 1.1.x (chore(ci): add prerelease flag)
**PR:** #2664 | **Last activity:** 2026-12-15T00:35:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-02 | **Labels:** prerelease tests | **URL:** https://github.com/scverse/scvi-tools/pull/2664

Backport PR #2663: chore(ci): add prerelease flag

## #2662: Backport PR #2660 on branch 1.2.x (chore(ci): remove on push hook from optional test workflows)
**PR:** #2662 | **Last activity:** 2026-12-15T00:35:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2662

Backport PR #2660: chore(ci): remove on push hook from optional test workflows

## #2661: Backport PR #2660 on branch 1.1.x (chore(ci): remove on push hook from optional test workflows)
**PR:** #2661 | **Last activity:** 2026-12-15T00:35:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2661

Backport PR #2660: chore(ci): remove on push hook from optional test workflows

## #2655: Backport PR #2653 on branch 1.2.x (chore(misc): rename dotfiles, copy over .gitignore)
**PR:** #2655 | **Last activity:** 2026-12-15T00:35:05Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2655

Backport PR #2653: chore(misc): rename dotfiles, copy over .gitignore

## #2652: Backport PR #2651 on branch 1.2.x (chore(misc): remove code of conduct)
**PR:** #2652 | **Last activity:** 2026-12-15T00:34:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2652

Backport PR #2651: chore(misc): remove code of conduct

## #2650: Backport PR #2649 on branch 1.2.x (chore(docs): move release notes to changelog.md)
**PR:** #2650 | **Last activity:** 2026-12-15T00:34:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2650

Backport PR #2649: chore(docs): move release notes to changelog.md

## #2647: Backport PR #2646 on branch 1.2.x (chore(train): remove metrics callback and additional_val_metrics)
**PR:** #2647 | **Last activity:** 2026-12-15T00:34:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2647

Backport PR #2646: chore(train): remove metrics callback and additional_val_metrics

## #2671: Backport PR #2644 on branch 1.2.x (chore(module): remove unused code paths in scanvae loss)
**PR:** #2671 | **Last activity:** 2026-12-15T00:34:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2671

Backport PR #2644: chore(module): remove unused code paths in scanvae loss

## #2643: Backport PR #2640 on branch 1.2.x (fix(model): fix docstring in multivi get_normalized_expression)
**PR:** #2643 | **Last activity:** 2026-12-15T00:34:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2643

Backport PR #2640: fix(model): fix docstring in multivi get_normalized_expression

## #2642: Backport PR #2640 on branch 1.1.x (fix(model): fix docstring in multivi get_normalized_expression)
**PR:** #2642 | **Last activity:** 2026-12-15T00:34:05Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2642

Backport PR #2640: fix(model): fix docstring in multivi get_normalized_expression

## #2638: Backport PR #2637 on branch 1.2.x (chore(external): remove velovi preprocess functions)
**PR:** #2638 | **Last activity:** 2026-12-15T00:33:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2638

Backport PR #2637: chore(external): remove velovi preprocess functions

## #2719: Backport PR #2636 on branch 1.2.x (docs: update installation instructions)
**PR:** #2719 | **Last activity:** 2026-12-15T00:33:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-04-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2719

Backport PR #2636: docs: update installation instructions

## #2630: Backport PR #2629 on branch 1.2.x (chore(test): add pre batch key condscvi save)
**PR:** #2630 | **Last activity:** 2026-12-15T00:33:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2630

Backport PR #2629: chore(test): add pre batch key condscvi save

## #2633: Backport PR #2626 on branch 1.2.x (feat(model): support batch key in condscvi)
**PR:** #2633 | **Last activity:** 2026-12-15T00:33:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2633

Backport PR #2626: feat(model): support batch key in condscvi

## #2617: Backport PR #2615 on branch 1.2.x (feat(hub): add unsigned arg to hubmodel s3 pull)
**PR:** #2617 | **Last activity:** 2026-12-15T00:33:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-19 | **Labels:** private tests | **URL:** https://github.com/scverse/scvi-tools/pull/2617

Backport PR #2615: feat(hub): add unsigned arg to hubmodel s3 pull

## #2612: Backport PR #2611 on branch 1.2.x (feat(external): add velovi to external)
**PR:** #2612 | **Last activity:** 2026-12-15T00:33:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2612

Backport PR #2611: feat(external): add velovi to external

## #2621: Backport PR #2608 on branch 1.2.x (Deprecation warning for scvi.nn._utils.one_hot, in favour of PyTorch version)
**PR:** #2621 | **Last activity:** 2026-12-15T00:32:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-21 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2621

Backport PR #2608: Deprecation warning for scvi.nn._utils.one_hot, in favour of PyTorch version

## #2606: Backport PR #2605 on branch 1.2.x ([feat] add support for datamodules in autotune)
**PR:** #2606 | **Last activity:** 2026-12-15T00:32:45Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2606

Backport PR #2605: [feat] add support for datamodules in autotune

## #2604: Backport PR #2603 on branch 1.2.x ([feat] add option to generate synthetic coords)
**PR:** #2604 | **Last activity:** 2026-12-15T00:32:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-06 | **URL:** https://github.com/scverse/scvi-tools/pull/2604

Backport PR #2603: [feat] add option to generate synthetic coords

## #2595: Backport PR #2594 on branch 1.2.x ([misc] use module constants, clean up typing and docs in `VAE`)
**PR:** #2595 | **Last activity:** 2026-12-15T00:32:25Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2595

Backport PR #2594: [misc] use module constants, clean up typing and docs in `VAE`

## #2591: Backport PR #2590 on branch 1.2.x ([misc] address long comment lines)
**PR:** #2591 | **Last activity:** 2026-12-15T00:32:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2591

Backport PR #2590: [misc] address long comment lines

## #2589: Backport PR #2588 on branch 1.2.x (remove `InvalidParameterError`)
**PR:** #2589 | **Last activity:** 2026-12-15T00:32:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2589

Backport PR #2588: remove `InvalidParameterError`

## #2585: Backport PR #2584 on branch 1.2.x ([releases] add date for 1.1.2)
**PR:** #2585 | **Last activity:** 2026-12-15T00:31:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2585

Backport PR #2584: [releases] add date for 1.1.2

## #2827: Backport PR #2578 on branch 1.2.x (Reference mapping with MuData-based models)
**PR:** #2827 | **Last activity:** 2026-12-15T00:31:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-06-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2827

Backport PR #2578: Reference mapping with MuData-based models

## #2579: Backport PR #2576 on branch 1.2.x ([feat] implementation of batch embeddings for `SCVI`)
**PR:** #2579 | **Last activity:** 2026-12-15T00:31:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2579

Backport PR #2576: [feat] implementation of batch embeddings for `SCVI`

## #2575: Backport PR #2574 on branch 1.2.x ([feat] add extendable embedding class)
**PR:** #2575 | **Last activity:** 2026-12-15T00:31:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-28 | **URL:** https://github.com/scverse/scvi-tools/pull/2575

Backport PR #2574: [feat] add extendable embedding class

## #2572: Backport PR #2570 on branch 1.2.x ([ci] switch from pytest-cov to coverage)
**PR:** #2572 | **Last activity:** 2026-12-15T00:31:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2572

Backport PR #2570: [ci] switch from pytest-cov to coverage

## #2571: Backport PR #2570 on branch 1.1.x ([ci] switch from pytest-cov to coverage)
**PR:** #2571 | **Last activity:** 2026-12-15T00:31:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2571

Backport PR #2570: [ci] switch from pytest-cov to coverage

## #2566: Backport PR #2564 on branch 1.2.x ([ci] add 1.2.x to build workflow)
**PR:** #2566 | **Last activity:** 2026-12-15T00:30:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2566

Backport PR #2564: [ci] add 1.2.x to build workflow

## #2565: Backport PR #2564 on branch 1.1.x ([ci] add 1.2.x to build workflow)
**PR:** #2565 | **Last activity:** 2026-12-15T00:30:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2565

Backport PR #2564: [ci] add 1.2.x to build workflow

## #2563: Backport PR #2561 on branch 1.2.x (refactor `scvi.autotune` with functional API)
**PR:** #2563 | **Last activity:** 2026-12-15T00:30:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2563

Backport PR #2561: refactor `scvi.autotune` with functional API

## #2560: Backport PR #2559 on branch 1.2.x ([ci] add 1.2.x to test workflows)
**PR:** #2560 | **Last activity:** 2026-12-15T00:30:25Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2560

Backport PR #2559: [ci] add 1.2.x to test workflows

## #2558: Backport PR #2557 on branch 1.2.x (remove `reporter` argument in `ModelTuner`)
**PR:** #2558 | **Last activity:** 2026-12-15T00:30:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2558

Backport PR #2557: remove `reporter` argument in `ModelTuner`

## #2555: Backport PR #2553 on branch 1.2.x ([ci] remove pre flag from tests)
**PR:** #2555 | **Last activity:** 2026-12-15T00:30:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2555

Backport PR #2553: [ci] remove pre flag from tests

## #2554: Backport PR #2553 on branch 1.1.x ([ci] remove pre flag from tests)
**PR:** #2554 | **Last activity:** 2026-12-15T00:29:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2554

Backport PR #2553: [ci] remove pre flag from tests

## #2556: Backport PR #2552 on branch 1.2.x (remove `use_defaults` arg from `ModelTuner`)
**PR:** #2556 | **Last activity:** 2026-12-15T00:29:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2556

Backport PR #2552: remove `use_defaults` arg from `ModelTuner`

## #2544: Backport PR #2542 on branch 1.2.x ([deprecation] deprecate `data.cellxgene`)
**PR:** #2544 | **Last activity:** 2026-12-15T00:29:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2544

Backport PR #2542: [deprecation] deprecate `data.cellxgene`

## #2540: Backport PR #2538 on branch 1.2.x ([releases] start 1.1.2 release)
**PR:** #2540 | **Last activity:** 2026-12-15T00:29:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2540

Backport PR #2538: [releases] start 1.1.2 release

## #2539: Backport PR #2538 on branch 1.1.x ([releases] start 1.1.2 release)
**PR:** #2539 | **Last activity:** 2026-12-15T00:29:15Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2539

Backport PR #2538: [releases] start 1.1.2 release

## #2536: Backport PR #2534 on branch 1.2.x (add release date to 1.1.1 release)
**PR:** #2536 | **Last activity:** 2026-12-15T00:29:05Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2536

Backport PR #2534: add release date to 1.1.1 release

## #2535: Backport PR #2534 on branch 1.1.x (add release date to 1.1.1 release)
**PR:** #2535 | **Last activity:** 2026-12-15T00:28:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2535

Backport PR #2534: add release date to 1.1.1 release

## #2533: Backport PR #2531 on branch 1.2.x (Address AnnData 0.10 deprecations)
**PR:** #2533 | **Last activity:** 2026-12-15T00:28:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2533

Backport PR #2531: Address AnnData 0.10 deprecations

## #2532: Backport PR #2531 on branch 1.1.x (Address AnnData 0.10 deprecations)
**PR:** #2532 | **Last activity:** 2026-12-15T00:28:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2532

Backport PR #2531: Address AnnData 0.10 deprecations

## #2528: Backport PR #2526 on branch 1.2.x (Update release checklist)
**PR:** #2528 | **Last activity:** 2026-12-15T00:28:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-20 | **URL:** https://github.com/scverse/scvi-tools/pull/2528

Backport PR #2526: Update release checklist

## #2527: Backport PR #2526 on branch 1.1.x (Update release checklist)
**PR:** #2527 | **Last activity:** 2026-12-15T00:28:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-20 | **URL:** https://github.com/scverse/scvi-tools/pull/2527

Backport PR #2526: Update release checklist

## #2525: Backport PR #2522 on branch 1.2.x (Allow for non-default user params in `POISSONVI`)
**PR:** #2525 | **Last activity:** 2026-12-15T00:28:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2525

Backport PR #2522: Allow for non-default user params in `POISSONVI`

## #2524: Backport PR #2522 on branch 1.1.x (Allow for non-default user params in `POISSONVI`)
**PR:** #2524 | **Last activity:** 2026-12-15T00:27:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2524

Backport PR #2522: Allow for non-default user params in `POISSONVI`

## #2520: Backport PR #2518 on branch 1.2.x (Add CUDA 12 to CI)
**PR:** #2520 | **Last activity:** 2026-12-15T00:27:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-16 | **URL:** https://github.com/scverse/scvi-tools/pull/2520

Backport PR #2518: Add CUDA 12 to CI

## #2519: Backport PR #2518 on branch 1.1.x (Add CUDA 12 to CI)
**PR:** #2519 | **Last activity:** 2026-12-15T00:27:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-16 | **URL:** https://github.com/scverse/scvi-tools/pull/2519

Backport PR #2518: Add CUDA 12 to CI

## #2515: Backport PR #2514 on branch 1.1.x (Start 1.1.1 release)
**PR:** #2515 | **Last activity:** 2026-12-15T00:27:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-14 | **URL:** https://github.com/scverse/scvi-tools/pull/2515

Backport PR #2514: Start 1.1.1 release

## #2513: Backport PR #2512 on branch 1.1.x (Bump to post2 and add date to release)
**PR:** #2513 | **Last activity:** 2026-12-15T00:27:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-13 | **URL:** https://github.com/scverse/scvi-tools/pull/2513

Backport PR #2512: Bump to post2 and add date to release

## #2511: Backport PR #2510 on branch 1.1.x (Bump to 1.1.0post1)
**PR:** #2511 | **Last activity:** 2026-12-15T00:27:05Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-13 | **URL:** https://github.com/scverse/scvi-tools/pull/2511

Backport PR #2510: Bump to 1.1.0post1

## #2509: Backport PR #2508 on branch 1.1.x (Update tutorials head for release)
**PR:** #2509 | **Last activity:** 2026-12-15T00:26:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-13 | **URL:** https://github.com/scverse/scvi-tools/pull/2509

Backport PR #2508: Update tutorials head for release

## #2505: Backport PR #2504 on branch 1.1.x (Update ruff pre-commit)
**PR:** #2505 | **Last activity:** 2026-12-15T00:26:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-12 | **URL:** https://github.com/scverse/scvi-tools/pull/2505

Backport PR #2504: Update ruff pre-commit

## #2503: Backport PR #2502 on branch 1.1.x (Update tutorials head)
**PR:** #2503 | **Last activity:** 2026-12-15T00:26:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-12 | **URL:** https://github.com/scverse/scvi-tools/pull/2503

Backport PR #2502: Update tutorials head

## #2500: Backport PR #2497 on branch 1.1.x (Increase line length to 99)
**PR:** #2500 | **Last activity:** 2026-12-15T00:26:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2500

Backport PR #2497: Increase line length to 99

## #2495: Backport PR #2494 on branch 1.1.x (Make `use_observed_lib_size` arg adjustable in `LDVAE`)
**PR:** #2495 | **Last activity:** 2026-12-15T00:26:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2495

Backport PR #2494: Make `use_observed_lib_size` arg adjustable in `LDVAE`

## #2492: Backport PR #2491 on branch 1.1.x (Remove default criticism import)
**PR:** #2492 | **Last activity:** 2026-12-15T00:26:05Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2492

Backport PR #2491: Remove default criticism import

## #2488: Backport PR #2487 on branch 1.1.x (Add token to codecov action)
**PR:** #2488 | **Last activity:** 2026-12-15T00:25:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2488

Backport PR #2487: Add token to codecov action

## #2489: Backport PR #2485 on branch 1.1.x (Use anndata `CSCDataset` and `CSRDataset` for type checks)
**PR:** #2489 | **Last activity:** 2026-12-15T00:25:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2489

Backport PR #2485: Use anndata `CSCDataset` and `CSRDataset` for type checks

## #2483: Backport PR #2482 on branch 1.1.x (Remove chex dependency)
**PR:** #2483 | **Last activity:** 2026-12-15T00:25:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2483

Backport PR #2482: Remove chex dependency

## #2481: Backport PR #2480 on branch 1.1.x (Make xarray and sparse optional deps, lazy load criticism)
**PR:** #2481 | **Last activity:** 2026-12-15T00:25:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2481

Backport PR #2480: Make xarray and sparse optional deps, lazy load criticism

## #2479: Backport PR #2478 on branch 1.1.x (Add support for Ray 2.8-2.9)
**PR:** #2479 | **Last activity:** 2026-12-15T00:25:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2479

Backport PR #2478: Add support for Ray 2.8-2.9

## #2477: Backport PR #2475 on branch 1.1.x (Remove Pandas pin)
**PR:** #2477 | **Last activity:** 2026-12-15T00:25:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2477

Backport PR #2475: Remove Pandas pin

## #2476: Backport PR #2474 on branch 1.1.x (Temporarily remove cellxgene-census dependency, remove chex upperbound)
**PR:** #2476 | **Last activity:** 2026-12-15T00:24:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2476

Backport PR #2474: Temporarily remove cellxgene-census dependency, remove chex upperbound

## #2470: Backport PR #2469 on branch 1.1.x (Update to codecov-action v4)
**PR:** #2470 | **Last activity:** 2026-12-15T00:24:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-06 | **URL:** https://github.com/scverse/scvi-tools/pull/2470

Backport PR #2469: Update to codecov-action v4

## #2484: Backport PR #2467 on branch 1.1.x (Add API for custom dataloaders in `SCVI`)
**PR:** #2484 | **Last activity:** 2026-12-15T00:24:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2484

Backport PR #2467: Add API for custom dataloaders in `SCVI`

## #2468: Backport PR #2466 on branch 1.1.x (Update tutorials head)
**PR:** #2468 | **Last activity:** 2026-12-15T00:24:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2468

Backport PR #2466: Update tutorials head

## #2465: Backport PR #2463 on branch 1.1.x (Add scANVI fix tutorial to index)
**PR:** #2465 | **Last activity:** 2026-12-15T00:24:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2465

Backport PR #2463: Add scANVI fix tutorial to index

## #2464: Backport PR #2462 on branch 1.1.x (Bump version to 1.1.0)
**PR:** #2464 | **Last activity:** 2026-12-15T00:24:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2464

Backport PR #2462: Bump version to 1.1.0

## #2460: Backport PR #2458 on branch 1.1.x (Update codecov and readthedocs yaml)
**PR:** #2460 | **Last activity:** 2026-12-15T00:23:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-31 | **URL:** https://github.com/scverse/scvi-tools/pull/2460

Backport PR #2458: Update codecov and readthedocs yaml

## #2459: Backport PR #2457 on branch 1.1.x (Remove unused files)
**PR:** #2459 | **Last activity:** 2026-12-15T00:23:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-31 | **URL:** https://github.com/scverse/scvi-tools/pull/2459

Backport PR #2457: Remove unused files

## #2456: Backport PR #2455 on branch 1.1.x (Add macos m1 test workflow)
**PR:** #2456 | **Last activity:** 2026-12-15T00:23:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-31 | **URL:** https://github.com/scverse/scvi-tools/pull/2456

Backport PR #2455: Add macos m1 test workflow

## #2454: Backport PR #2453 on branch 1.1.x (Update tutorials head)
**PR:** #2454 | **Last activity:** 2026-12-15T00:23:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-31 | **URL:** https://github.com/scverse/scvi-tools/pull/2454

Backport PR #2453: Update tutorials head

## #2451: Backport PR #2450 on branch 1.1.x (Remove black and flake8 as deps)
**PR:** #2451 | **Last activity:** 2026-12-15T00:23:15Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2451

Backport PR #2450: Remove black and flake8 as deps

## #2447: Backport PR #2446 on branch 1.1.x (Fix reinitialization error in GIMVI)
**PR:** #2447 | **Last activity:** 2026-12-15T00:23:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-29 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2447

Backport PR #2446: Fix reinitialization error in GIMVI

## #2445: Backport PR #2444 on branch 1.1.x (Change workflow names)
**PR:** #2445 | **Last activity:** 2026-12-15T00:22:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-25 | **Labels:** all tests, prerelease tests | **URL:** https://github.com/scverse/scvi-tools/pull/2445

Backport PR #2444: Change workflow names

## #2442: Backport PR #2441 on branch 1.1.x (Update workflows)
**PR:** #2442 | **Last activity:** 2026-12-15T00:22:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-25 | **Labels:** all tests | **URL:** https://github.com/scverse/scvi-tools/pull/2442

Backport PR #2441: Update workflows

## #2440: Backport PR #2438 on branch 1.1.x (Add label triage to cuda, private test workflows)
**PR:** #2440 | **Last activity:** 2026-12-15T00:22:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-25 | **Labels:** all tests | **URL:** https://github.com/scverse/scvi-tools/pull/2440

Backport PR #2438: Add label triage to cuda, private test workflows

## #2439: Backport PR #2437 on branch 1.1.x (Switch cuda docker image tag)
**PR:** #2439 | **Last activity:** 2026-12-15T00:22:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2439

Backport PR #2437: Switch cuda docker image tag

## #2436: Backport PR #2435 on branch 1.1.x (Upgrade actions to setup-python v5)
**PR:** #2436 | **Last activity:** 2026-12-15T00:22:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2436

Backport PR #2435: Upgrade actions to setup-python v5

## #2426: Backport PR #2425 on branch 1.1.x (Fix hub model test names)
**PR:** #2426 | **Last activity:** 2026-12-15T00:22:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2426

Backport PR #2425: Fix hub model test names

## #2423: Backport PR #2422 on branch 1.1.x (Add clearer error message to `poisson_gene_selection`)
**PR:** #2423 | **Last activity:** 2026-12-15T00:21:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2423

Backport PR #2422: Add clearer error message to `poisson_gene_selection`

## #2419: Backport PR #2418 on branch 1.1.x (Check build on PR to backport branches)
**PR:** #2419 | **Last activity:** 2026-12-15T00:21:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2419

Backport PR #2418: Check build on PR to backport branches

## #2417: Backport PR #2416 on branch 1.1.x (Update workflows)
**PR:** #2417 | **Last activity:** 2026-12-15T00:21:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2417

Backport PR #2416: Update workflows

## #2414: Backport PR #2413 on branch 1.1.x (Add workflow for private tests)
**PR:** #2414 | **Last activity:** 2026-12-15T00:21:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2414

Backport PR #2413: Add workflow for private tests

## #2412: Backport PR #2410 on branch 1.1.x (Change release checklist)
**PR:** #2412 | **Last activity:** 2026-12-15T00:21:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2412

Backport PR #2410: Change release checklist

## #2407: Backport PR #2406 on branch 1.1.x (Add write permissions to release workflow)
**PR:** #2407 | **Last activity:** 2026-12-15T00:21:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2407

Backport PR #2406: Add write permissions to release workflow

## #2405: Backport PR #2404 on branch 1.1.x (Remove pypi token from workflow)
**PR:** #2405 | **Last activity:** 2026-12-15T00:20:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2405

Backport PR #2404: Remove pypi token from workflow

## #2403: Backport PR #2402 on branch 1.1.x (Update tutorials head)
**PR:** #2403 | **Last activity:** 2026-12-15T00:20:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2403

Backport PR #2402: Update tutorials head

## #2401: Backport PR #2400 on branch 1.1.x (Bump version to 1.1.0rc2)
**PR:** #2401 | **Last activity:** 2026-12-15T00:20:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2401

Backport PR #2400: Bump version to 1.1.0rc2

## #2397: Backport PR #2396 on branch 1.1.x (Switch from `optax.additive_weight_decay` to `optax.add_decayed_weights`)
**PR:** #2397 | **Last activity:** 2026-12-15T00:20:25Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2397

Backport PR #2396: Switch from `optax.additive_weight_decay` to `optax.add_decayed_weights`

## #2398: Backport PR #2395 on branch 1.1.x (Fix repr for custom distributions, add optional constraint)
**PR:** #2398 | **Last activity:** 2026-12-15T00:20:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2398

Backport PR #2395: Fix repr for custom distributions, add optional constraint

## #2385: Backport PR #2382 on branch 1.1.x (Add `save` method to `HubModel` and `HubMetadata`)
**PR:** #2385 | **Last activity:** 2026-12-15T00:20:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2024-01-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2385

Backport PR #2382: Add `save` method to `HubModel` and `HubMetadata`

**@martinkim0:** Failing because of https://github.com/pydata/xarray/issues/8602

## #2415: Backport PR #2378 on branch 1.1.x (Add support for S3 in `HubModel`)
**PR:** #2415 | **Last activity:** 2026-12-15T00:19:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2415

Backport PR #2378: Add support for S3 in `HubModel`

## #2384: Backport PR #2377 on branch 1.1.x (Clean up posterior predictive sample methods)
**PR:** #2384 | **Last activity:** 2026-12-15T00:19:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2024-01-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2384

Backport PR #2377: Clean up posterior predictive sample methods

**@martinkim0:** Failing because of https://github.com/pydata/xarray/issues/8602

## #2374: Backport PR #2373 on branch 1.1.x (Add seed argument for pymde)
**PR:** #2374 | **Last activity:** 2026-12-15T00:19:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-12-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2374

Backport PR #2373: Add seed argument for pymde

## #2499: Backport PR #2371 on branch 1.1.x (Add option to error on url response)
**PR:** #2499 | **Last activity:** 2026-12-15T00:19:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-02-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2499

Backport PR #2371: Add option to error on url response

## #2369: Backport PR #2368 on branch 1.1.x (Fix error message in `LayerField.transfer_field`)
**PR:** #2369 | **Last activity:** 2026-12-15T00:19:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-12-13 | **URL:** https://github.com/scverse/scvi-tools/pull/2369

Backport PR #2368: Fix error message in `LayerField.transfer_field`

## #2367: Backport PR #2366 on branch 1.1.x (Properly use `batch_size` in `GIMVI._make_scvi_dls`)
**PR:** #2367 | **Last activity:** 2026-12-15T00:19:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-12-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2367

Backport PR #2366: Properly use `batch_size` in `GIMVI._make_scvi_dls`

## #2921: Backport PR #2362 on branch 1.2.x (Fixes error in get losses functions)
**PR:** #2921 | **Last activity:** 2026-12-15T00:18:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-07-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2921

Backport PR #2362: Fixes error in get losses functions

## #2389: Backport PR #2361 on branch 1.1.x (Can criticism indices)
**PR:** #2389 | **Last activity:** 2026-12-15T00:18:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2024-01-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2389

Backport PR #2361: Can criticism indices

## #2359: Backport PR #2358 on branch 1.1.x (Add rc to version)
**PR:** #2359 | **Last activity:** 2026-12-15T00:18:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-12-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2359

Backport PR #2358: Add rc to version

## #2357: Backport PR #2356 on branch 1.1.x (Update tutorials head for release candidate)
**PR:** #2357 | **Last activity:** 2026-12-15T00:18:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-12-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2357

Backport PR #2356: Update tutorials head for release candidate

## #2354: Backport PR #2353 on branch 1.1.x (Add gdown to tutorial deps)
**PR:** #2354 | **Last activity:** 2026-12-15T00:18:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-12-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2354

Backport PR #2353: Add gdown to tutorial deps

## #2352: Backport PR #2351 on branch 1.1.x (Add jupyter to tutorials deps)
**PR:** #2352 | **Last activity:** 2026-12-15T00:18:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-12-06 | **URL:** https://github.com/scverse/scvi-tools/pull/2352

Backport PR #2351: Add jupyter to tutorials deps

## #2290: Backport PR #2286 on branch 1.0.x (Bump version to 1.0.4)
**PR:** #2290 | **Last activity:** 2026-12-15T00:17:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-10-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2290

Backport PR #2286: Bump version to 1.0.4

## #2235: Backport PR #2234 on branch 1.0.x (Add date to 1.0.3 release)
**PR:** #2235 | **Last activity:** 2026-12-15T00:17:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-08-14 | **URL:** https://github.com/scverse/scvi-tools/pull/2235

Backport PR #2234: Add date to 1.0.3 release

## #2233: Backport PR #2232 on branch 1.0.x (Update tutorials)
**PR:** #2233 | **Last activity:** 2026-12-15T00:17:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-08-14 | **URL:** https://github.com/scverse/scvi-tools/pull/2233

Backport PR #2232: Update tutorials

## #2231: Backport PR #2226 on branch 1.0.x (Fix references to tutorials)
**PR:** #2231 | **Last activity:** 2026-12-15T00:17:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-08-14 | **URL:** https://github.com/scverse/scvi-tools/pull/2231

Backport PR #2226: Fix references to tutorials

## #2223: Backport PR #2222 on branch 1.0.x (Migrate flax frozen dicts to dict)
**PR:** #2223 | **Last activity:** 2026-12-15T00:17:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-08-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2223

Backport PR #2222: Migrate flax frozen dicts to dict

## #2213: Backport PR #2212 on branch 1.0.x (Fix legacy convert for pandas 2.0)
**PR:** #2213 | **Last activity:** 2026-12-15T00:17:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2213

Backport PR #2212: Fix legacy convert for pandas 2.0

## #2209: Backport PR #2208 on branch 1.0.x (Bump to 1.0.3, update tutorials)
**PR:** #2209 | **Last activity:** 2026-12-15T00:16:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2209

Backport PR #2208: Bump to 1.0.3, update tutorials

## #2190: Backport PR #2189 on branch 1.0.x (Add docstring for scanvi unlabeled category)
**PR:** #2190 | **Last activity:** 2026-12-15T00:16:45Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2190

Backport PR #2189: Add docstring for scanvi unlabeled category

## #2207: Backport PR #2185 on branch 1.0.x (Fix references page)
**PR:** #2207 | **Last activity:** 2026-12-15T00:16:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2207

Backport PR #2185: Fix references page

## #2206: Backport PR #2180 on branch 1.0.x (Update tutorial indexes with subdirectories)
**PR:** #2206 | **Last activity:** 2026-12-15T00:16:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2206

Backport PR #2180: Update tutorial indexes with subdirectories

## #2168: Backport PR #2167 on branch 1.0.x (Disable auto mps selection)
**PR:** #2168 | **Last activity:** 2026-12-15T00:16:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2168

Backport PR #2167: Disable auto mps selection

## #2169: Backport PR #2162 on branch 1.0.x (Use training plan arg in pyro)
**PR:** #2169 | **Last activity:** 2026-12-15T00:16:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2169

Backport PR #2162: Use training plan arg in pyro

## #2157: Backport PR #2156 on branch 1.0.x (Bump to 1.0.2 and update release notes)
**PR:** #2157 | **Last activity:** 2026-12-15T00:15:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2157

Backport PR #2156: Bump to 1.0.2 and update release notes

## #2155: Backport PR #2154 on branch 1.0.x (Update tutorials and add release notes)
**PR:** #2155 | **Last activity:** 2026-12-15T00:15:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2155

Backport PR #2154: Update tutorials and add release notes

## #2151: Backport PR #2149 on branch 1.1.x (Add 1.1.x to default test workflow)
**PR:** #2151 | **Last activity:** 2026-12-15T00:15:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2151

Backport PR #2149: Add 1.1.x to default test workflow

## #2153: Backport PR #2144 on branch 1.1.x (Add prerelease workflow to scheduled action)
**PR:** #2153 | **Last activity:** 2026-12-15T00:15:24Z
**State:** closed | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2153

Backport PR #2144: Add prerelease workflow to scheduled action

## #2139: Backport PR #2138 on branch 1.0.x (Bump to 1.0.1, add missing release notes)
**PR:** #2139 | **Last activity:** 2026-12-15T00:15:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-04 | **URL:** https://github.com/scverse/scvi-tools/pull/2139

Backport PR #2138: Bump to 1.0.1, add missing release notes

## #2148: Backport PR #2136 on branch 1.1.x (Add validation metrics callback option to trainer )
**PR:** #2148 | **Last activity:** 2026-12-15T00:15:04Z
**State:** closed | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2148

Backport PR #2136: Add validation metrics callback option to trainer

## #2150: Backport PR #2132 on branch 1.1.x (Upper bound chex for possible docs fix)
**PR:** #2150 | **Last activity:** 2026-12-15T00:14:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2150

Backport PR #2132: Upper bound chex for possible docs fix

## #2137: Backport PR #2132 on branch 1.0.x (Upper bound chex for possible docs fix)
**PR:** #2137 | **Last activity:** 2026-12-15T00:14:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-04 | **URL:** https://github.com/scverse/scvi-tools/pull/2137

Backport PR #2132: Upper bound chex for possible docs fix

## #2147: Backport PR #2130 on branch 1.1.x (Remove deprecated setting options)
**PR:** #2147 | **Last activity:** 2026-12-15T00:14:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-07-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2147

Backport PR #2130: Remove deprecated setting options

## #2116: Backport PR #2115 on branch 1.1.x (Remove deprecated `Literal` compat class)
**PR:** #2116 | **Last activity:** 2026-12-15T00:14:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-06-28 | **URL:** https://github.com/scverse/scvi-tools/pull/2116

Backport PR #2115: Remove deprecated `Literal` compat class

## #2088: Backport PR #2087 on branch 1.0.x (Bump version to 1.0.0)
**PR:** #2088 | **Last activity:** 2026-12-15T00:14:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-06-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2088

Backport PR #2087: Bump version to 1.0.0

## #2085: Backport PR #2083 on branch 1.0.x (Refactor heuristic max epochs as util fn)
**PR:** #2085 | **Last activity:** 2026-12-15T00:14:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-06-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2085

Backport PR #2083: Refactor heuristic max epochs as util fn

## #2081: Backport PR #2079 on branch 1.0.x (Update tutorials for scbasset motif)
**PR:** #2081 | **Last activity:** 2026-12-15T00:13:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-06-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2081

Backport PR #2079: Update tutorials for scbasset motif

## #2080: Backport PR #2078 on branch 1.0.x (Lower bound numpyro)
**PR:** #2080 | **Last activity:** 2026-12-15T00:13:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-06-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2080

Backport PR #2078: Lower bound numpyro

## #2077: Backport PR #2075 on branch 1.0.x (Fix typo in JaxSCVI example)
**PR:** #2077 | **Last activity:** 2026-12-15T00:13:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2023-06-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2077

Backport PR #2075: Fix typo in JaxSCVI example

**@martinkim0:** Failing because of changes in [Jax 0.4.11](https://jax.readthedocs.io/en/latest/changelog.html#jax-0-4-11-may-31-2023) released yesterday, leading to an error in Numpyro

## #2070: Backport PR #2066 on branch 1.0.x (Update tutorials for lvmde)
**PR:** #2070 | **Last activity:** 2026-12-15T00:13:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-05-31 | **URL:** https://github.com/scverse/scvi-tools/pull/2070

Backport PR #2066: Update tutorials for lvmde

## #2086: Backport PR #2064 on branch 1.0.x (Lvmde hparams)
**PR:** #2086 | **Last activity:** 2026-12-15T00:13:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-06-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2086

Backport PR #2064: Lvmde hparams

## #2084: Backport PR #2063 on branch 1.0.x (Add option for a linear classifer in scANVI)
**PR:** #2084 | **Last activity:** 2026-12-15T00:13:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-06-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2084

Backport PR #2063: Add option for a linear classifer in scANVI

## #2067: Backport PR #2060 on branch 1.0.x (Add `deregister_manager` function to base model class)
**PR:** #2067 | **Last activity:** 2026-12-15T00:12:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-05-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2067

Backport PR #2060: Add `deregister_manager` function to base model class

## #2082: Backport PR #2058 on branch 1.0.x (Add `scvi.criticism`)
**PR:** #2082 | **Last activity:** 2026-12-15T00:12:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-06-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2082

Backport PR #2058: Add `scvi.criticism`

## #2057: Backport PR #2055 on branch 1.0.x (Fix device warnings)
**PR:** #2057 | **Last activity:** 2026-12-15T00:12:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-05-23 | **URL:** https://github.com/scverse/scvi-tools/pull/2057

Backport PR #2055: Fix device warnings

## #2048: Backport PR #2045 on branch 1.0.x (Add warning if MPS selected as accelerator)
**PR:** #2048 | **Last activity:** 2026-12-15T00:12:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-05-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2048

Backport PR #2045: Add warning if MPS selected as accelerator

## #2047: Backport PR #2044 on branch 1.0.x (Filter jax gpu warning)
**PR:** #2047 | **Last activity:** 2026-12-15T00:12:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-05-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2047

Backport PR #2044: Filter jax gpu warning

## #2049: Backport PR #2043 on branch 1.0.x (Add training loss to progress bar)
**PR:** #2049 | **Last activity:** 2026-12-15T00:12:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-05-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2049

Backport PR #2043: Add training loss to progress bar

## #2042: Backport PR #2040 on branch 1.0.x (Update contributing branch creation)
**PR:** #2042 | **Last activity:** 2026-12-15T00:11:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-05-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2042

Backport PR #2040: Update contributing branch creation

## #2041: Backport PR #2039 on branch 1.0.x (Update CI with 1.0.x)
**PR:** #2041 | **Last activity:** 2026-12-15T00:11:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-05-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2041

Backport PR #2039: Update CI with 1.0.x

## #2062: Backport PR #2032 on branch 1.0.x (Fix subsampling in SemiSupervisedDataLoader)
**PR:** #2062 | **Last activity:** 2026-12-15T00:11:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-05-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2062

Backport PR #2032: Fix subsampling in SemiSupervisedDataLoader

## #2056: Backport PR #2027 on branch 1.0.x (Throw error when initializing SOLO from SCVI with extra covariates)
**PR:** #2056 | **Last activity:** 2026-12-15T00:11:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-05-23 | **URL:** https://github.com/scverse/scvi-tools/pull/2056

Backport PR #2027: Throw error when initializing SOLO from SCVI with extra covariates

## #2113: Backport PR #2025 on branch 1.1.x (Move `__repr__` to `BaseMinifiedModeModelClass`)
**PR:** #2113 | **Last activity:** 2026-12-15T00:11:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-06-28 | **URL:** https://github.com/scverse/scvi-tools/pull/2113

Backport PR #2025: Move `__repr__` to `BaseMinifiedModeModelClass`

## #2106: Backport PR #1977 on branch 1.0.x (Test against Python 3.11)
**PR:** #2106 | **Last activity:** 2026-12-15T00:11:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-06-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2106

Backport PR #1977: Test against Python 3.11

## #1974: Backport PR #1973 on branch 0.20.x (Bump version to 0.20.3)
**PR:** #1974 | **Last activity:** 2026-12-15T00:10:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-03-21 | **URL:** https://github.com/scverse/scvi-tools/pull/1974

Backport PR #1973: Bump version to 0.20.3

## #1969: Backport PR #1967 on branch 0.20.x (Let ruff know about numpydoc)
**PR:** #1969 | **Last activity:** 2026-12-15T00:10:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-03-17 | **URL:** https://github.com/scverse/scvi-tools/pull/1969

Backport PR #1967: Let ruff know about numpydoc

## #1968: Backport PR #1966 on branch 0.20.x (update notebooks)
**PR:** #1968 | **Last activity:** 2026-12-15T00:10:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-03-17 | **URL:** https://github.com/scverse/scvi-tools/pull/1968

Backport PR #1966: update notebooks

## #1963: Backport PR #1962 on branch 0.20.x (fix peakvi scarches test)
**PR:** #1963 | **Last activity:** 2026-12-15T00:10:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-03-17 | **URL:** https://github.com/scverse/scvi-tools/pull/1963

Backport PR #1962: fix peakvi scarches test

## #1964: Backport PR #1960 on branch 0.20.x (Expose `device` arg for `scvi.hub` load functions)
**PR:** #1964 | **Last activity:** 2026-12-15T00:10:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-03-17 | **URL:** https://github.com/scverse/scvi-tools/pull/1964

Backport PR #1960: Expose `device` arg for `scvi.hub` load functions

## #1954: Backport PR #1953 on branch 0.20.x (0.20.2 release)
**PR:** #1954 | **Last activity:** 2026-12-15T00:10:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-03-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1954

Backport PR #1953: 0.20.2 release

## #1947: Backport PR #1944 on branch 0.20.x (Fix mde docs reference)
**PR:** #1947 | **Last activity:** 2026-12-15T00:09:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-03-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1947

Backport PR #1944: Fix mde docs reference

## #1938: Backport PR #1936 on branch 0.20.x (Log individual loss terms in MultVI LossOutput)
**PR:** #1938 | **Last activity:** 2026-12-15T00:09:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-03-02 | **URL:** https://github.com/scverse/scvi-tools/pull/1938

Backport PR #1936: Log individual loss terms in MultVI LossOutput

## #1933: Backport PR #1932 on branch 0.20.x (fix return dist docstring)
**PR:** #1933 | **Last activity:** 2026-12-15T00:09:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-28 | **URL:** https://github.com/scverse/scvi-tools/pull/1933

Backport PR #1932: fix return dist docstring

## #1934: Backport PR #1930 on branch 0.20.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #1934 | **Last activity:** 2026-12-15T00:09:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-28 | **URL:** https://github.com/scverse/scvi-tools/pull/1934

Backport PR #1930: [pre-commit.ci] pre-commit autoupdate

## #1924: Backport PR #1923 on branch 0.20.x (remove flake8 file)
**PR:** #1924 | **Last activity:** 2026-12-15T00:09:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1924

Backport PR #1923: remove flake8 file

## #1922: Backport PR #1921 on branch 0.20.x (Switch to Ruff)
**PR:** #1922 | **Last activity:** 2026-12-15T00:09:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1922

Backport PR #1921: Switch to Ruff

## #1916: Backport PR #1915 on branch 0.20.x (stage release 0.20.1)
**PR:** #1916 | **Last activity:** 2026-12-15T00:08:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/1916

Backport PR #1915: stage release 0.20.1

## #1914: Backport PR #1913 on branch 0.20.x (Fix Lightning callback hook )
**PR:** #1914 | **Last activity:** 2026-12-15T00:08:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1914

Backport PR #1913: Fix Lightning callback hook

## #1911: Backport PR #1909 on branch 0.20.x (Patch jax device issues)
**PR:** #1911 | **Last activity:** 2026-12-15T00:08:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-18 | **URL:** https://github.com/scverse/scvi-tools/pull/1911

Backport PR #1909: Patch jax device issues

## #1910: Backport PR #1907 on branch 0.20.x (Upperbound jax, jaxlib due to jit/pjit issue)
**PR:** #1910 | **Last activity:** 2026-12-15T00:08:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-18 | **URL:** https://github.com/scverse/scvi-tools/pull/1910

Backport PR #1907: Upperbound jax, jaxlib due to jit/pjit issue

## #1899: Backport PR #1898 on branch 0.20.x (Disable `test_hub_model_push_to_hf`)
**PR:** #1899 | **Last activity:** 2026-12-15T00:08:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1899

Backport PR #1898: Disable `test_hub_model_push_to_hf`

## #1900: Backport PR #1897 on branch 0.20.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #1900 | **Last activity:** 2026-12-15T00:08:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1900

Backport PR #1897: [pre-commit.ci] pre-commit autoupdate

## #1896: Backport PR #1895 on branch 0.20.x (fix elbo metric global kl term used in logging)
**PR:** #1896 | **Last activity:** 2026-12-15T00:07:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-06 | **URL:** https://github.com/scverse/scvi-tools/pull/1896

Backport PR #1895: fix elbo metric global kl term used in logging

## #1893: Backport PR #1891 on branch 0.20.x (Collate release notes)
**PR:** #1893 | **Last activity:** 2026-12-15T00:07:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-02-03 | **URL:** https://github.com/scverse/scvi-tools/pull/1893

Backport PR #1891: Collate release notes

## #1890: Backport PR #1889 on branch 0.20.x (Add 0.20.x backporting branch to CI)
**PR:** #1890 | **Last activity:** 2026-12-15T00:07:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2023-02-01 | **URL:** https://github.com/scverse/scvi-tools/pull/1890

Backport PR #1889: Add 0.20.x backporting branch to CI

**@adamgayoso:** @martinkim0 @watiss this is failing because it likely doesn't have access to the secret. I'm wondering how we can get around this.

## #1965: Backport PR #1829 on branch 0.20.x (Typo: missing right quotation mark)
**PR:** #1965 | **Last activity:** 2026-12-15T00:07:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-03-17 | **URL:** https://github.com/scverse/scvi-tools/pull/1965

Backport PR #1829: Typo: missing right quotation mark

## #1809: Backport PR #1808 on branch 0.19.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #1809 | **Last activity:** 2026-12-15T00:07:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-11-28 | **URL:** https://github.com/scverse/scvi-tools/pull/1809

Backport PR #1808: [pre-commit.ci] pre-commit autoupdate

## #1948: Backport PR #1804 on branch 0.20.x (Deprecated setup_anndata in stereoscope.)
**PR:** #1948 | **Last activity:** 2026-12-15T00:07:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2023-03-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1948

Backport PR #1804: Deprecated setup_anndata in stereoscope.

## #1792: Backport PR #1791 on branch 0.19.x (Fix `JaxTrainingPlan` to update `global_step`)
**PR:** #1792 | **Last activity:** 2026-12-15T00:06:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-11-17 | **URL:** https://github.com/scverse/scvi-tools/pull/1792

Backport PR #1791: Fix `JaxTrainingPlan` to update `global_step`

## #1788: Backport PR #1787 on branch 0.19.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #1788 | **Last activity:** 2026-12-15T00:06:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-11-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1788

Backport PR #1787: [pre-commit.ci] pre-commit autoupdate

## #1777: Backport PR #1776 on branch 0.19.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #1777 | **Last activity:** 2026-12-15T00:06:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-10-31 | **URL:** https://github.com/scverse/scvi-tools/pull/1777

Backport PR #1776: [pre-commit.ci] pre-commit autoupdate

## #1742: Backport PR #1741 on branch 0.18.x (Fix unused param)
**PR:** #1742 | **Last activity:** 2026-12-15T00:06:25Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-10-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1742

Backport PR #1741: Fix unused param

## #1739: Backport PR #1737 on branch 0.18.x (Fix `n_proteins` usage in MULTIVI)
**PR:** #1739 | **Last activity:** 2026-12-15T00:06:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-10-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1739

Backport PR #1737: Fix `n_proteins` usage in MULTIVI

## #1703: Backport PR #1702 on branch 0.17.x (Quick fix in poisson sample() function for vae)
**PR:** #1703 | **Last activity:** 2026-12-15T00:06:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1703

Backport PR #1702: Quick fix in poisson sample() function for vae

## #1701: Backport PR #1700 on branch 0.17.x (fix jax state, bug in .pop)
**PR:** #1701 | **Last activity:** 2026-12-15T00:05:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1701

Backport PR #1700: fix jax state, bug in .pop

## #1704: Backport PR #1694 on branch 0.17.x (Add release notes for v0.17.4, bump version.)
**PR:** #1704 | **Last activity:** 2026-12-15T00:05:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1704

Backport PR #1694: Add release notes for v0.17.4, bump version.

## #1698: Backport PR #1692 on branch 0.17.x (bugfix old torch trying to use m1 gpu)
**PR:** #1698 | **Last activity:** 2026-12-15T00:05:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1698

Backport PR #1692: bugfix old torch trying to use m1 gpu

## #1687: Backport PR #1686 on branch 0.17.x (Max epochs must be int)
**PR:** #1687 | **Last activity:** 2026-12-15T00:05:33Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-16 | **URL:** https://github.com/scverse/scvi-tools/pull/1687

Backport PR #1686: Max epochs must be int

## #1679: Backport PR #1678 on branch 0.17.x (Doc touchups: linkcode, hoverxref, grid)
**PR:** #1679 | **Last activity:** 2026-12-15T00:05:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1679

Backport PR #1678: Doc touchups: linkcode, hoverxref, grid

## #1675: Backport PR #1674 on branch 0.17.x (fix cell2location notebook)
**PR:** #1675 | **Last activity:** 2026-12-15T00:05:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1675

Backport PR #1674: fix cell2location notebook

## #1676: Backport PR #1671 on branch 0.17.x (change to super().__init__())
**PR:** #1676 | **Last activity:** 2026-12-15T00:04:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1676

Backport PR #1671: change to super().__init__()

## #1668: Backport PR #1667 on branch 0.17.x (Update publication links)
**PR:** #1668 | **Last activity:** 2026-12-15T00:04:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1668

Backport PR #1667: Update publication links

## #1699: Backport PR #1665 on branch 0.17.x (Adapt flax to use any mutable states used by a model generically)
**PR:** #1699 | **Last activity:** 2026-12-15T00:04:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1699

Backport PR #1665: Adapt flax to use any mutable states used by a model generically

## #1666: Backport PR #1660 on branch 0.17.x (Fix typo in the logic for throwing exception in the VAE module)
**PR:** #1666 | **Last activity:** 2026-12-15T00:04:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1666

Backport PR #1660: Fix typo in the logic for throwing exception in the VAE module

## #1658: Backport PR #1657 on branch 0.17.x (Use updated tutorials and fix gallery page, bump version for release)
**PR:** #1658 | **Last activity:** 2026-12-15T00:04:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-26 | **URL:** https://github.com/scverse/scvi-tools/pull/1658

Backport PR #1657: Use updated tutorials and fix gallery page, bump version for release

## #1656: Backport PR #1655 on branch 0.17.x (Update 0.17.2 rel notes)
**PR:** #1656 | **Last activity:** 2026-12-15T00:04:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-25 | **URL:** https://github.com/scverse/scvi-tools/pull/1656

Backport PR #1655: Update 0.17.2 rel notes

## #1651: Backport PR #1650 on branch 0.17.x (Add 0.17.2 release notes + fix missing 0.17.1)
**PR:** #1651 | **Last activity:** 2026-12-15T00:03:55Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-23 | **URL:** https://github.com/scverse/scvi-tools/pull/1651

Backport PR #1650: Add 0.17.2 release notes + fix missing 0.17.1

## #1653: Backport PR #1649 on branch 0.17.x (Fix `encode`/`decode` calls in JVAE by replacing them with `inference`/`generative` calls)
**PR:** #1653 | **Last activity:** 2026-12-15T00:03:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-23 | **URL:** https://github.com/scverse/scvi-tools/pull/1653

Backport PR #1649: Fix `encode`/`decode` calls in JVAE by replacing them with `inference`/`generative` calls

## #1647: Backport PR #1645 on branch 0.17.x (Remove poetry lock, use newer build system)
**PR:** #1647 | **Last activity:** 2026-12-15T00:03:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1647

Backport PR #1645: Remove poetry lock, use newer build system

## #1643: Backport PR #1639 on branch 0.17.x (Fix toalvi `max_epochs`)
**PR:** #1643 | **Last activity:** 2026-12-15T00:03:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-19 | **URL:** https://github.com/scverse/scvi-tools/pull/1643

Backport PR #1639: Fix toalvi `max_epochs`

## #1642: Backport PR #1637 on branch 0.17.x (Update doctrings for continuous and categorical covariate docstrings)
**PR:** #1642 | **Last activity:** 2026-12-15T00:03:15Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-19 | **URL:** https://github.com/scverse/scvi-tools/pull/1642

Backport PR #1637: Update doctrings for continuous and categorical covariate docstrings

## #1648: Backport PR #1636 on branch 0.17.x (fix pyro global step tracking)
**PR:** #1648 | **Last activity:** 2026-12-15T00:03:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1648

Backport PR #1636: fix pyro global step tracking

## #1664: Backport PR #1631 on branch 0.17.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #1664 | **Last activity:** 2026-12-15T00:02:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-11 | **URL:** https://github.com/scverse/scvi-tools/pull/1664

Backport PR #1631: [pre-commit.ci] pre-commit autoupdate

## #1635: Backport PR #1629 on branch 0.17.x (Cellassign fixes for additional covariates)
**PR:** #1635 | **Last activity:** 2026-12-15T00:02:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1635

Backport PR #1629: Cellassign fixes for additional covariates

## #1626: Backport PR #1625 on branch 0.17.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #1626 | **Last activity:** 2026-12-15T00:02:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-01 | **URL:** https://github.com/scverse/scvi-tools/pull/1626

Backport PR #1625: [pre-commit.ci] pre-commit autoupdate

## #1624: Backport PR #1623 on branch 0.17.x (Flake8 fixes)
**PR:** #1624 | **Last activity:** 2026-12-15T00:02:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-07-31 | **URL:** https://github.com/scverse/scvi-tools/pull/1624

Backport PR #1623: Flake8 fixes

## #1681: Backport PR #1622 on branch 0.17.x (Update to PyTorch Lightning 1.7)
**PR:** #1681 | **Last activity:** 2026-12-15T00:02:15Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1681

Backport PR #1622: Update to PyTorch Lightning 1.7

## #1680: Backport PR #1618 on branch 0.17.x (Likelihood params bugfix)
**PR:** #1680 | **Last activity:** 2026-12-15T00:02:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-09-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1680

Backport PR #1618: Likelihood params bugfix

## #1630: Backport PR #1615 on branch 0.17.x (Remove unused instance vars in JaxModuleWrapper)
**PR:** #1630 | **Last activity:** 2026-12-15T00:01:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-08-08 | **URL:** https://github.com/scverse/scvi-tools/pull/1630

Backport PR #1615: Remove unused instance vars in JaxModuleWrapper

## #1617: Backport PR #1612 on branch 0.17.x (Add a static method on the BaseModelClass to return the AnnDataManger's full registry )
**PR:** #1617 | **Last activity:** 2026-12-15T00:01:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-07-27 | **URL:** https://github.com/scverse/scvi-tools/pull/1617

Backport PR #1612: Add a static method on the BaseModelClass to return the AnnDataManger's full registry

## #1606: Backport PR #1605 on branch 0.17.x (Update test.yml for 0.17.x github actions)
**PR:** #1606 | **Last activity:** 2026-12-15T00:01:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-07-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1606

Backport PR #1605: Update test.yml for 0.17.x github actions

## #1602: Backport PR #1601 on branch 0.17.x (0.17.1 staging)
**PR:** #1602 | **Last activity:** 2026-12-15T00:01:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-07-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1602

Backport PR #1601: 0.17.1 staging

## #1604: Backport PR #1580 on branch 0.17.x ([Jax] Remove is_training from JaxVAE constructor)
**PR:** #1604 | **Last activity:** 2026-12-15T00:01:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-07-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1604

Backport PR #1580: [Jax] Remove is_training from JaxVAE constructor

## #1567: Backport PR #1566 on branch 0.16.x (Fix `kl_weight` bug in `AdversarialTrainingPlan` and update release notes for 0.16.4)
**PR:** #1567 | **Last activity:** 2026-12-15T00:01:05Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-06-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1567

Backport PR #1566: Fix `kl_weight` bug in `AdversarialTrainingPlan` and update release notes for 0.16.4

## #1558: Backport PR #1557 on branch 0.16.x (Prep 0.16.3 release)
**PR:** #1558 | **Last activity:** 2026-12-15T00:00:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-06-04 | **URL:** https://github.com/scverse/scvi-tools/pull/1558

Backport PR #1557: Prep 0.16.3 release

## #1524: Backport PR #1523 on branch 0.16.x (add rel note to index)
**PR:** #1524 | **Last activity:** 2026-12-15T00:00:53Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1524

Backport PR #1523: add rel note to index

## #1538: Backport PR #1537 on branch 0.16.x (0.16.2 release staging)
**PR:** #1538 | **Last activity:** 2026-12-15T00:00:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-05-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1538

Backport PR #1537: 0.16.2 release staging

## #1536: Backport PR #1535 on branch 0.16.x (Create release.yml github action)
**PR:** #1536 | **Last activity:** 2026-12-15T00:00:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-05-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1536

Backport PR #1535: Create release.yml github action

## #1534: Backport PR #1532 on branch 0.16.x (Fix `loss_kwargs` in `AdversarialTrainingPlan`)
**PR:** #1534 | **Last activity:** 2026-12-15T00:00:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-05-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1534

Backport PR #1532: Fix `loss_kwargs` in `AdversarialTrainingPlan`

## #1533: Backport PR #1527 on branch 0.16.x (Fix error when no backup URL provided)
**PR:** #1533 | **Last activity:** 2026-12-15T00:00:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-05-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1533

Backport PR #1527: Fix error when no backup URL provided

## #1522: Backport PR #1520 on branch 0.16.x (0.16.1 release staging)
**PR:** #1522 | **Last activity:** 2026-12-14T23:59:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1522

Backport PR #1520: 0.16.1 release staging

## #1521: Backport PR #1519 on branch 0.16.x (scanvi scarches fixes)
**PR:** #1521 | **Last activity:** 2026-12-14T23:59:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1521

Backport PR #1519: scanvi scarches fixes

## #1518: Backport PR #1517 on branch 0.16.x (add 0.16.x to CI)
**PR:** #1518 | **Last activity:** 2026-12-14T23:59:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1518

Backport PR #1517: add 0.16.x to CI

## #1516: Backport PR #1515 on branch 0.16.x (Scanvi bug fixes)
**PR:** #1516 | **Last activity:** 2026-12-14T23:59:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1516

Backport PR #1515: Scanvi bug fixes

## #1481: Backport PR #1479 on branch 0.15.x (Fix LDA note bugs)
**PR:** #1481 | **Last activity:** 2026-12-14T23:59:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-31 | **URL:** https://github.com/scverse/scvi-tools/pull/1481

Backport PR #1479: Fix LDA note bugs

## #1478: Backport PR #1475 on branch 0.15.x (Fix unnecessary warnings, logger propagate)
**PR:** #1478 | **Last activity:** 2026-12-14T23:59:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-30 | **URL:** https://github.com/scverse/scvi-tools/pull/1478

Backport PR #1475: Fix unnecessary warnings, logger propagate

## #1476: Backport PR #1473 on branch 0.15.x (pin memory False!)
**PR:** #1476 | **Last activity:** 2026-12-14T23:58:55Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-29 | **URL:** https://github.com/scverse/scvi-tools/pull/1476

Backport PR #1473: pin memory False!

## #1480: Backport PR #1467 on branch 0.15.x (Add generic types file)
**PR:** #1480 | **Last activity:** 2026-12-14T23:58:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-31 | **URL:** https://github.com/scverse/scvi-tools/pull/1480

Backport PR #1467: Add generic types file

## #1471: Backport PR #1466 on branch 0.15.x (Prep 0.15.4 release)
**PR:** #1471 | **Last activity:** 2026-12-14T23:58:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-28 | **URL:** https://github.com/scverse/scvi-tools/pull/1471

Backport PR #1466: Prep 0.15.4 release

## #1465: Backport PR #1463 on branch 0.15.x (Peakvi ref update)
**PR:** #1465 | **Last activity:** 2026-12-14T23:58:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-28 | **URL:** https://github.com/scverse/scvi-tools/pull/1465

Backport PR #1463: Peakvi ref update

## #1461: Backport PR #1460 on branch 0.15.x (Prep 0.15.3 release)
**PR:** #1461 | **Last activity:** 2026-12-14T23:58:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-25 | **URL:** https://github.com/scverse/scvi-tools/pull/1461

Backport PR #1460: Prep 0.15.3 release

## #1459: Backport PR #1458 on branch 0.15.x (SCANVI bug fixes)
**PR:** #1459 | **Last activity:** 2026-12-14T23:58:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2022-03-24 | **URL:** https://github.com/scverse/scvi-tools/pull/1459

Backport PR #1458: SCANVI bug fixes

**@adamgayoso:** @jjhong922 reason this fails is a new jinja release on pypi has some breaking changes in nbsphinx. We can just wait it out

## #1454: Backport PR #1451 on branch 0.15.x (fix prepare query data when model trained with cuda)
**PR:** #1454 | **Last activity:** 2026-12-14T23:57:55Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-21 | **URL:** https://github.com/scverse/scvi-tools/pull/1454

Backport PR #1451: fix prepare query data when model trained with cuda

## #1453: Backport PR #1448 on branch 0.15.x (nbsphinx dark mode)
**PR:** #1453 | **Last activity:** 2026-12-14T23:57:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1453

Backport PR #1448: nbsphinx dark mode

## #1469: Backport PR #1447 on branch 0.15.x (Scale ELBO by a scalar using poutine.scale)
**PR:** #1469 | **Last activity:** 2026-12-14T23:57:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-28 | **URL:** https://github.com/scverse/scvi-tools/pull/1469

Backport PR #1447: Scale ELBO by a scalar using poutine.scale

## #1470: Backport PR #1446 on branch 0.15.x (Simplify changing the training plan for pyro)
**PR:** #1470 | **Last activity:** 2026-12-14T23:57:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-28 | **URL:** https://github.com/scverse/scvi-tools/pull/1470

Backport PR #1446: Simplify changing the training plan for pyro

## #1452: Backport PR #1445 on branch 0.15.x (Remove softplus in AmortizedLDA for cell topic variance)
**PR:** #1452 | **Last activity:** 2026-12-14T23:57:15Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1452

Backport PR #1445: Remove softplus in AmortizedLDA for cell topic variance

## #1443: Backport PR #1442 on branch 0.15.x (version bump, release notes, new tutorial)
**PR:** #1443 | **Last activity:** 2026-12-14T23:57:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1443

Backport PR #1442: version bump, release notes, new tutorial

## #1440: Backport PR #1439 on branch 0.15.x (Error on random kwargs in setup_anndata)
**PR:** #1440 | **Last activity:** 2026-12-14T23:56:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1440

Backport PR #1439: Error on random kwargs in setup_anndata

## #1438: Backport PR #1437 on branch 0.15.x (Solo train fixes)
**PR:** #1438 | **Last activity:** 2026-12-14T23:56:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1438

Backport PR #1437: Solo train fixes

## #1441: Backport PR #1434 on branch 0.15.x (add arches query data prep)
**PR:** #1441 | **Last activity:** 2026-12-14T23:56:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1441

Backport PR #1434: add arches query data prep

## #1433: Backport PR #1431 on branch 0.15.x (Fix warning for old model version when using scArches)
**PR:** #1433 | **Last activity:** 2026-12-14T23:56:30Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1433

Backport PR #1431: Fix warning for old model version when using scArches

## #1435: Backport PR #1428 on branch 0.15.x (switch to myst markdown docs)
**PR:** #1435 | **Last activity:** 2026-12-14T23:56:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1435

Backport PR #1428: switch to myst markdown docs

## #1436: Backport PR #1427 on branch 0.15.x (remove setuptools)
**PR:** #1436 | **Last activity:** 2026-12-14T23:56:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1436

Backport PR #1427: remove setuptools

## #1426: Backport PR #1425 on branch 0.15.x (update tutorials)
**PR:** #1426 | **Last activity:** 2026-12-14T23:56:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-11 | **URL:** https://github.com/scverse/scvi-tools/pull/1426

Backport PR #1425: update tutorials

## #1423: Backport PR #1421 on branch 0.15.x (version bump, prepare patch release)
**PR:** #1423 | **Last activity:** 2026-12-14T23:55:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-11 | **URL:** https://github.com/scverse/scvi-tools/pull/1423

Backport PR #1421: version bump, prepare patch release

## #1419: Backport PR #1417 on branch 0.15.x (Use `_make_obs_column_categorical` for `CategoricalJointObsmField`)
**PR:** #1419 | **Last activity:** 2026-12-14T23:55:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1419

Backport PR #1417: Use `_make_obs_column_categorical` for `CategoricalJointObsmField`

## #1418: Backport PR #1416 on branch 0.15.x (Transfer when copy detected)
**PR:** #1418 | **Last activity:** 2026-12-14T23:55:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1418

Backport PR #1416: Transfer when copy detected

## #1414: Backport PR #1413 on branch 0.15.x (fix masks for totalvi normalized expression)
**PR:** #1414 | **Last activity:** 2026-12-14T23:55:22Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-09 | **URL:** https://github.com/scverse/scvi-tools/pull/1414

Backport PR #1413: fix masks for totalvi normalized expression

## #1420: Backport PR #1415 on branch 0.15.x (autoclass template, document shared attrs in `BaseModel`)
**PR:** #1420 | **Last activity:** 2026-12-14T23:55:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1420

Backport PR #1415: autoclass template, document shared attrs in `BaseModel`

## #1412: Backport PR #1411 on branch 0.15.x (solo setup anndata doesn't use count data)
**PR:** #1412 | **Last activity:** 2026-12-14T23:54:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-09 | **URL:** https://github.com/scverse/scvi-tools/pull/1412

Backport PR #1411: solo setup anndata doesn't use count data

## #1424: Backport PR #1406 on branch 0.15.x (Implement and use `JaxBaseModuleClass`, add simple validation loop)
**PR:** #1424 | **Last activity:** 2026-12-14T23:54:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-11 | **URL:** https://github.com/scverse/scvi-tools/pull/1424

Backport PR #1406: Implement and use `JaxBaseModuleClass`, add simple validation loop

## #1405: Backport PR #1403 on branch 0.15.x (create setup and remove @nn.compact)
**PR:** #1405 | **Last activity:** 2026-12-14T23:54:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1405

Backport PR #1403: create setup and remove @nn.compact

## #1401: Backport PR #1400 on branch 0.15.x (Mention ecosystem in tutorials page)
**PR:** #1401 | **Last activity:** 2026-12-14T23:54:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-03 | **URL:** https://github.com/scverse/scvi-tools/pull/1401

Backport PR #1400: Mention ecosystem in tutorials page

## #1398: Backport PR #1396 on branch 0.15.x (Org update links)
**PR:** #1398 | **Last activity:** 2026-12-14T23:54:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-02 | **URL:** https://github.com/scverse/scvi-tools/pull/1398

Backport PR #1396: Org update links

## #1397: Backport PR #1395 on branch 0.15.x (DO NOT MERGE: Test PR after Org move)
**PR:** #1397 | **Last activity:** 2026-12-14T23:54:04Z
**State:** closed | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-02 | **URL:** https://github.com/scverse/scvi-tools/pull/1397

Backport PR #1395: DO NOT MERGE: Test PR after Org move

## #1394: Backport PR #1393 on branch 0.15.x (Remove `labels_key` from MultiVI)
**PR:** #1394 | **Last activity:** 2026-12-14T23:53:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-02 | **URL:** https://github.com/scverse/scvi-tools/pull/1394

Backport PR #1393: Remove `labels_key` from MultiVI

## #1399: Backport PR #1386 on branch 0.15.x (scvi-tools NB parameterization for numpyro)
**PR:** #1399 | **Last activity:** 2026-12-14T23:53:48Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-02 | **URL:** https://github.com/scverse/scvi-tools/pull/1399

Backport PR #1386: scvi-tools NB parameterization for numpyro

## #1391: Backport PR #1390 on branch 0.15.x (stage release notes for patch)
**PR:** #1391 | **Last activity:** 2026-12-14T23:53:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/1391

Backport PR #1390: stage release notes for patch

## #1404: Backport PR #1385 on branch 0.15.x (JAXSCVI multi particles)
**PR:** #1404 | **Last activity:** 2026-12-14T23:53:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-03-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1404

Backport PR #1385: JAXSCVI multi particles

## #1337: Backport PR #1336 on branch 0.14.x (Release notes and version bump for 0.14.6)
**PR:** #1337 | **Last activity:** 2026-12-14T23:53:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-02-06 | **URL:** https://github.com/scverse/scvi-tools/pull/1337

Backport PR #1336: Release notes and version bump for 0.14.6

## #1329: Backport PR #1328 on branch 0.14.x (update conda installation)
**PR:** #1329 | **Last activity:** 2026-12-14T23:53:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-02-03 | **URL:** https://github.com/scverse/scvi-tools/pull/1329

Backport PR #1328: update conda installation

## #1300: Backport PR #1296 on branch 0.14.x (Add release note 0.14.5 to the index so it shows up on the site)
**PR:** #1300 | **Last activity:** 2026-12-14T23:53:02Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-01-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1300

Backport PR #1296: Add release note 0.14.5 to the index so it shows up on the site

## #1326: Backport PR #1311 on branch 0.14.x (Refresh readme, move tasks image into docs)
**PR:** #1326 | **Last activity:** 2026-12-14T23:52:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-02-02 | **URL:** https://github.com/scverse/scvi-tools/pull/1326

Backport PR #1311: Refresh readme, move tasks image into docs

## #1318: Backport PR #1311 on branch 0.14.x (Refresh readme, move tasks image into docs)
**PR:** #1318 | **Last activity:** 2026-12-14T23:52:54Z
**State:** closed | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2022-01-31 | **URL:** https://github.com/scverse/scvi-tools/pull/1318

Backport PR #1311: Refresh readme, move tasks image into docs

**@adamgayoso:** This one is waiting on the backport of #1317

## #1316: Backport PR #1311 on branch 0.14.x (Refresh readme, move tasks image into docs)
**PR:** #1316 | **Last activity:** 2026-12-14T23:52:54Z
**State:** closed | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-01-31 | **URL:** https://github.com/scverse/scvi-tools/pull/1316

Backport PR #1311: Refresh readme, move tasks image into docs

## #1335: Backport PR #1309 on branch 0.14.x (temp pin setuptools so package can install)
**PR:** #1335 | **Last activity:** 2026-12-14T23:52:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2022-02-06 | **URL:** https://github.com/scverse/scvi-tools/pull/1335

Backport PR #1309: temp pin setuptools so package can install

## #1287: Backport PR #1284 on branch 0.14.x (Copy the scvi state dict during `SCANVI` initialization to prevent it from being overwritten within `scvi_model`)
**PR:** #1287 | **Last activity:** 2026-12-14T23:52:25Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-12-03 | **URL:** https://github.com/scverse/scvi-tools/pull/1287

Backport PR #1284: Copy the scvi state dict during `SCANVI` initialization to prevent it from being overwritten within `scvi_model`

## #1289: Backport PR #1282 on branch 0.14.x (Fix bug in overriding missing protein handling in totalVI)
**PR:** #1289 | **Last activity:** 2026-12-14T23:52:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-12-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1289

Backport PR #1282: Fix bug in overriding missing protein handling in totalVI

## #1275: Backport PR #1274 on branch 0.14.x (Update tutorials for 0.14.5, prepare release)
**PR:** #1275 | **Last activity:** 2026-12-14T23:52:05Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1275

Backport PR #1274: Update tutorials for 0.14.5, prepare release

## #1270: Backport PR #1269 on branch 0.14.x (Min kl weight only for pyro)
**PR:** #1270 | **Last activity:** 2026-12-14T23:51:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-19 | **URL:** https://github.com/scverse/scvi-tools/pull/1270

Backport PR #1269: Min kl weight only for pyro

## #1271: Backport PR #1267 on branch 0.14.x (Support for pyro messenger guide in posterior sampling)
**PR:** #1271 | **Last activity:** 2026-12-14T23:51:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-22 | **URL:** https://github.com/scverse/scvi-tools/pull/1271

Backport PR #1267: Support for pyro messenger guide in posterior sampling

## #1264: Backport PR #1263 on branch 0.14.x (release notes)
**PR:** #1264 | **Last activity:** 2026-12-14T23:51:42Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-16 | **URL:** https://github.com/scverse/scvi-tools/pull/1264

Backport PR #1263: release notes

## #1266: Backport PR #1265 on branch 0.14.x (bump version)
**PR:** #1266 | **Last activity:** 2026-12-14T23:51:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-16 | **URL:** https://github.com/scverse/scvi-tools/pull/1266

Backport PR #1265: bump version

## #1260: Backport PR #1259 on branch 0.14.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #1260 | **Last activity:** 2026-12-14T23:51:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1260

Backport PR #1259: [pre-commit.ci] pre-commit autoupdate

## #1262: Backport PR #1257 on branch 0.14.x (update model user guide tutorial)
**PR:** #1262 | **Last activity:** 2026-12-14T23:51:08Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-16 | **URL:** https://github.com/scverse/scvi-tools/pull/1262

Backport PR #1257: update model user guide tutorial

## #1258: Backport PR #1255 on branch 0.14.x (fix pyro load history)
**PR:** #1258 | **Last activity:** 2026-12-14T23:50:59Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1258

Backport PR #1255: fix pyro load history

## #1254: Backport PR #1246 on branch 0.14.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #1254 | **Last activity:** 2026-12-14T23:50:47Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1254

Backport PR #1246: [pre-commit.ci] pre-commit autoupdate

## #1256: Backport PR #1253 on branch 0.14.x (fix load example)
**PR:** #1256 | **Last activity:** 2026-12-14T23:50:45Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1256

Backport PR #1253: fix load example

## #1252: Backport PR #1251 on branch 0.14.x (Add override option for totalvi missing protein inference)
**PR:** #1252 | **Last activity:** 2026-12-14T23:50:35Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1252

Backport PR #1251: Add override option for totalvi missing protein inference

## #1233: Backport PR #1232 on branch 0.14.x (0.14.2 staging)
**PR:** #1233 | **Last activity:** 2026-12-14T23:50:27Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-10-18 | **URL:** https://github.com/scverse/scvi-tools/pull/1233

Backport PR #1232: 0.14.2 staging

## #1244: Backport PR #1242 on branch 0.14.x (Check if function based pyro module for `use_kl_weight`)
**PR:** #1244 | **Last activity:** 2026-12-14T23:50:18Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-10-28 | **URL:** https://github.com/scverse/scvi-tools/pull/1244

Backport PR #1242: Check if function based pyro module for `use_kl_weight`

## #1261: Backport PR #1231 on branch 0.14.x (Add the codebase overview schematic to docs)
**PR:** #1261 | **Last activity:** 2026-12-14T23:49:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-11-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1261

Backport PR #1231: Add the codebase overview schematic to docs

## #1229: Backport PR #1228 on branch 0.14.x (Bug fix: Stereoscope sc model loss)
**PR:** #1229 | **Last activity:** 2026-12-14T23:49:44Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-10-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1229

Backport PR #1228: Bug fix: Stereoscope sc model loss

## #1224: Backport PR #1223 on branch 0.14.x (Fix contributing docs)
**PR:** #1224 | **Last activity:** 2026-12-14T23:49:34Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-10-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1224

Backport PR #1223: Fix contributing docs

## #1222: Backport PR #1221 on branch 0.14.x (Bump version to 0.14.1 and minor tweaks to release notes)
**PR:** #1222 | **Last activity:** 2026-12-14T23:49:24Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-10-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1222

Backport PR #1221: Bump version to 0.14.1 and minor tweaks to release notes

## #1219: Backport PR #1218 on branch 0.14.x (Update release notes for v0.14.1)
**PR:** #1219 | **Last activity:** 2026-12-14T23:49:14Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-10-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1219

Backport PR #1218: Update release notes for v0.14.1

## #1217: Backport PR #1216 on branch 0.14.x (Remove verbose from early stopping)
**PR:** #1217 | **Last activity:** 2026-12-14T23:49:04Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-10-11 | **URL:** https://github.com/scverse/scvi-tools/pull/1217

Backport PR #1216: Remove verbose from early stopping

## #1214: Backport PR #1213 on branch 0.14.x (Update LDA tutorial image)
**PR:** #1214 | **Last activity:** 2026-12-14T23:48:54Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2021-10-08 | **URL:** https://github.com/scverse/scvi-tools/pull/1214

Backport PR #1213: Update LDA tutorial image

## #1138: Backport PR #1129 on branch 0.14.x (Update Documentation to explain how we make releases and backport patches)
**PR:** #1138 | **Last activity:** 2026-12-14T23:48:44Z
**State:** closed | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2021-09-02 | **URL:** https://github.com/scverse/scvi-tools/pull/1138

Backport PR #1129: Update Documentation to explain how we make releases and backport patches

**@adamgayoso:** Closing as this was opened too early, before 0.14.0 release

## #1128: Backport PR #1122 on branch msdtest2 (update r notebook)
**PR:** #1128 | **Last activity:** 2026-12-14T23:48:34Z
**State:** closed | **Author:** @meeseeksmachine | **Comments:** 1 | **Created:** 2021-09-02 | **URL:** https://github.com/scverse/scvi-tools/pull/1128

Backport PR #1122: update r notebook

**@watiss:** This was just a test of MeeseeksDev. Closing.

## #4157: Backport PR #4156 on branch 1.5.x (build(deps): bump the pre-commit group with 2 updates)
**PR:** #4157 | **Last activity:** 2026-12-14T14:04:40Z
**State:** merged | **Author:** @meeseeksmachine | **Comments:** 0 | **Created:** 2026-12-14 | **Labels:** dependencies, on-merge: backport to 1.5.x, pre_commit | **URL:** https://github.com/scverse/scvi-tools/pull/4157

Backport PR #4156: build(deps): bump the pre-commit group with 2 updates

## #4152: Fix typo in index.md
**PR:** #4152 | **Last activity:** 2026-12-09T05:59:24Z
**State:** merged | **Author:** @RyanVarghese14 | **Comments:** 0 | **Created:** 2026-12-09 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4152

Fixes a spelling error in `docs/user_guide/index.md`: "usign" to "using".

Documentation text only; no code or behaviour change.

## #4150: docs: remove destvi in R link
**PR:** #4150 | **Last activity:** 2026-12-08T14:15:48Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-08 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4150

## #4138: perf: v1.6.x: faster, lower-memory training, inference and DE; bug fixes
**PR:** #4138 | **Last activity:** 2026-12-08T13:22:45Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-03 | **Labels:** cuda tests, optional tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4138

## #4139: fix: bug fixes and dead-code cleanup from #4138, without the performance changes
**PR:** #4139 | **Last activity:** 2026-12-07T10:10:05Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-06 | **Labels:** autotune, cuda tests, private tests, optional tests, internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4139

Bring the correctness fixes, deprecations and dead-code removal of the
  performance audit branch (#4138) to main on their own, so they can be
  reviewed and released independently of the performance rewrites.

  Docs
  - Move the "Data loading and preparation" tutorial to the top of "Common Modelling Use Cases" and drop the single-tutorial "Quick start" section (the API overview card moves along with it).

  Fixed
  - pbmc_dataset keeps var["gene_symbols"] (anndata.concat merge="same").
  - TOTALVI.get_normalized_expression applied library_size once per transform batch.
  - get_marginal_ll(return_mean=True) weights minibatches by their size.
  - PosteriorPredictiveCheck: calibration_error used model1's quantiles for every model; coefficient_of_variation overwrote the stored samples.
  - MRVI: use_vmap=False sampled/normalized distances failed; any RuntimeError was reported as OOM; string covariates failed in the design matrix; get_outlier_cell_sample_pairs failed with batch_size > n_obs; expired deprecation warning removed.
  - METHYLVI honours transform_batch in normalized methylation, including None entries.
  - VELOVI.get_velocity / get_directional_uncertainty failed with gene_list (clip used all genes); ContrastiveVI.get_specific_normalized_expression failed with adata=None.
  - AUTOZI summary string was never shown; VampPrior.get_prior with several categorical covariates.
  - AnnTorchDataset reused the previous key's data for unsupported types when dask was installed; i …

## #2695: Fixes to pyro model initialisation & sampling [WIP]
**PR:** #2695 | **Last activity:** 2026-12-06T12:28:06Z
**State:** closed | **Author:** @vitkl | **Comments:** 9 | **Created:** 2024-04-07 | **Labels:** P1 | **URL:** https://github.com/scverse/scvi-tools/pull/2695

Addresses https://github.com/scverse/scvi-tools/issues/2616

Replaces https://github.com/scverse/scvi-tools/pull/1805

**@vitkl:** I don't fully understand the reason for the errors - they don't happen in `test_pyro_bayesian_regression_low_level`, `test_pyro_bayesian_regression`, `test_pyro_bayesian_regression_jit` - but they happen when using `train()` directly. This approach works for cell2location.

The difference maybe the timing when the plates are first used. I will look into this later.

**@vitkl:** Also this code for posterior sampling is indeed ~2-3x faster but it creates samples of huge observed data matrixes (copies data n_samples times - eg 1000):
```python
        if isinstance(self.module.guide, poutine.messenger.Messenger):
            # This already includes trace-replay behavior.
            sample = self.module.guide(*args, **kwargs)
```

An alternative way to deal with this issue would be this:
```python
        if isinstance(self.module.guide, poutine.messenger.Messenger):
            # This already includes trace-replay behavior.
            sample = self.module.guide(*args, **kwargs)
            # include and exclude requested sites
            sample = {k: v for k, v in sample.items() if k in return_sites}
            sample = {k: v for k, v in sample.ite …

**@martinkim0:** @vitkl hey sorry for the delay, I'm planning on taking a look at this tomorrow!

**@martinkim0:** This is actually my first time at taking a look at some of our Pyro code - I hadn't really interacted with it before. So I don't really understand the reason why some things are done, _e.g._, the warmup callbacks. I definitely need to take a deep dive into all of this.

However, it looks like both `PyroJitGuideWarmup` and `PyroModelGuideWarmup` are just passing in a single minibatch through the guide prior to the training loop, so I like the idea of having a method like `setup_pyro_model` that does this. I think this makes more sense in the training plan though, using one of the Lightning hooks such as `on_train_start`. And there's definitely something weird going on with tensors on different devices, and I think using one of the Lightning hooks would solve this since their backend will …

**@vitkl:** Just a brief reply. Happy to have a zoom call about pyro.

Pyro automatic variational distribution (Guide) doesn’t have any parameters until you do a first pass through the model and guide. When moving my code to multi-GPU training I found that this needs to be done in setup step of the Lightning workflow - otherwise parameters created on GPU don’t get moved between devices correctly - so it’s it would not in on_train_start. However, in the latest version the setup step also doesn’t work - as reported in the original issue. Moving the code to this function and calling it before using any Lightning workflow steps seems to solve the problem for cell2location and my other project.

Actually the reason for the errors might be resolved if you call both the model and guide with one batch (it’s p …

**@canergen on `scvi/model/base/_pyromixin.py`:** Better to do next(iter(dataloader)) to get a single batch. I think still having the class makes sense. Within this class, there can be a manual_start function.

**@canergen on `scvi/model/base/_pyromixin.py`:** Why do those two classes exist in the first place?

**@canergen:** Please split into two PRs. One for the warmup changes and one for the inference changes. This makes it easier to follow changes.

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/2616

## #3824: feat: First draft of scPoli
**PR:** #3824 | **Last activity:** 2026-12-05T12:46:13Z
**State:** open | **Author:** @canergen | **Comments:** 0 | **Created:** 2026-05-23 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3824

Draft of scPoli. Review with care.

## #4136: perf: several performance updates
**PR:** #4136 | **Last activity:** 2026-12-03T14:43:04Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-12-01 | **Labels:** cuda tests, optional tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4136

## #4137: fix: scvix exclude unlabeled cells from classification loss and mog_celltype prior
**PR:** #4137 | **Last activity:** 2026-12-03T06:48:29Z
**State:** open | **Author:** @SuleimanovShakir | **Comments:** 0 | **Created:** 2026-12-02 | **URL:** https://github.com/scverse/scvi-tools/pull/4137

Unlabeled cells have label code `n_labels - 1` (`LabelsWithUnlabeledObsField` puts the unlabeled category last), but SCVIX treats them as a labeled class in two places:

1. **Classification loss** (`VAEX.loss`): `mask = y != self.n_labels` is always True. Also, `y` is `(B, 1)` and the per-cell loss is `(B,)`, so `masked_select` broadcasts to `(B, B)` and the mean runs over all cells either way. As a result, "unlabeled" is trained as an extra cell type.
2. **`prior="mog_celltype"`**: `MogPrior(n_components=n_labels)` creates a component for the unlabeled category, and `get_prior` biases unlabeled cells towards it.

Changes:
- `VAEX.loss`: cross-entropy on labeled cells only; zero for a minibatch without labeled cells.
- `mog_celltype`: `n_components=n_labels - 1`; `MogPrior.get_prior` gives no cell-type bias to labels without a component (no change for labeled cells).
- Two regression tests with unlabeled cells in the data; both fail on the current code. The existing tests did not catch this because `synthetic_iid` has no unlabeled cells.

## #4079: ci: install CPU-only torch on GitHub-hosted Ubuntu test runners
**PR:** #4079 | **Last activity:** 2026-11-29T07:37:37Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-26 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4079

## #4124: fix(vivs): get_hier_importance works without fastcluster
**PR:** #4124 | **Last activity:** 2026-11-26T22:13:57Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-11-26 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4124

Fall back to scipy.cluster.hierarchy.linkage when fastcluster is not
  installed; fastcluster is still used when available. Add a test that
  blocks the import, update the user guide and CHANGELOG.

## #4115: Adding quantile-based minmax scaling to cytovi.scale
**PR:** #4115 | **Last activity:** 2026-11-26T14:48:05Z
**State:** merged | **Author:** @NavidadK | **Comments:** 6 | **Created:** 2026-11-23 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4115

This PR adds `method="quantile_minmax"` to scvi.external.cytovi.scale, an outlier-robust alternative to minmax.

## Method
Scales each feature independently using its lower ($1-q$) and upper ($q$) quantiles, where $q=0.999$ by default.

The transformation is defined as:

$$
x' = \frac{x - Q_{1-q}(X)}{Q_q(X) - Q_{1-q}(X)}
$$

- **Lower quantile:** Mapped to 0.
- **Upper quantile:** Mapped to 1.
- **`clip_quantile=True`:** Values outside the quantile boundaries are clipped to [0, 1].
- **`clip_quantile=False` (default):** Values outside the quantile boundaries can be below 0 or above 1.

This approach is a more robust version of the min_max scaling, where a fraction of $2q-1$ of the data will end up in the range $[0, 1]$ (with clip_quantile=False) or 100% (with clip_quantile=True). Features with a zero quantile range (constant features) are left unscaled, and a `UserWarning` is raised. Setting $q=1$ gives plain min-max scaling.

## New parameters on `scale()`
-`quantile: float = 0.999` sets the quantile $q$, which must be in $(0.5, 1]$.
-`clip_quantile: bool = False` clips the scaled values to $[0, 1]$.

## Usage
`cytovi.scale(adata, method="quantile_minmax", quantile=0.999, clip_quantile=False)`

**@ori-kron-wis:** @NavidadK It passes the tests. Make sure to stay updated with the main branch. Please add a changelog and let me know when we can merge it.

**@NavidadK:** Thanks! I added the changelog entry and the branch is up to date with main. Ready to merge from my side.

**@ori-kron-wis:** Please fix the Read the docs error

**@NavidadK:** Thanks for pointing it out! The Read the Docs error came from an unresolved {func} reference in the changelog entry. It's fixed now and the docs build passes.

**@ori-kron-wis:** @NavidadK, please run this command: `gh workflow disable XXX --repo NavidadK/scvi-tools ` from the terminal to disable the automatic and scheduled test workflow in your fork.

**@NavidadK:** Done, I disabled the test workflow in my fork.

## #4122: fix(hub): load scvi.external models from the hub
**PR:** #4122 | **Last activity:** 2026-11-26T14:30:07Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-11-26 | **Labels:** private tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4122

HubModel.model failed for models in scvi.external, such as the
  RNAStereoscope references on the scvi-tools Hugging Face Hub, with
  "module 'scvi.model' has no attribute 'RNAStereoscope'", because their
  metadata records scvi.model as the parent module.

  - HubModel.load_model falls back to scvi.model and scvi.external when the class is not in the recorded parent module, so models already uploaded load without re-uploading, and raises a clear ValueError when the class is found in neither.
  - HubMetadata.from_dir and HubModelCardHelper.from_dir infer model_parent_module from the model class when it is not given.
  - add test_hub_model_load_external_model
  - update CHANGELOG

## #4033: fix(totalvi): apply protein capture efficiency in posterior predictive samples
**PR:** #4033 | **Last activity:** 2026-11-23T20:03:18Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-23 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4033

close https://github.com/scverse/scvi-tools/issues/4022

## #3827: feat: scvix reformat
**PR:** #3827 | **Last activity:** 2026-11-19T13:16:44Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-05-28 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3827

## #4113: docs: add citing section and missing core references
**PR:** #4113 | **Last activity:** 2026-11-17T14:23:29Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-11-17 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4113

## #4108: docs: Updated scanpy link in scar
**PR:** #4108 | **Last activity:** 2026-11-15T13:30:51Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-11-15 | **Labels:** Still Needs Manual Backport, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4108

## #4101: style: switch to panache markdown formatting
**PR:** #4101 | **Last activity:** 2026-11-15T12:36:37Z
**State:** merged | **Author:** @flying-sheep | **Comments:** 0 | **Created:** 2026-11-12 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4101

## #4105: Backport PR #4102 on branch 1.5.x (ci: switch from pre-commit.ci to autofix.ci)
**PR:** #4105 | **Last activity:** 2026-11-13T16:48:38Z
**State:** merged | **Author:** @flying-sheep | **Comments:** 0 | **Created:** 2026-11-13 | **URL:** https://github.com/scverse/scvi-tools/pull/4105

backports #4102 as requested: https://github.com/scverse/scvi-tools/pull/4102#issuecomment-6831536834

## #4102: ci: switch from pre-commit.ci to autofix.ci
**PR:** #4102 | **Last activity:** 2026-11-12T17:53:25Z
**State:** merged | **Author:** @flying-sheep | **Comments:** 1 | **Created:** 2026-11-12 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4102

**@ori-kron-wis:** @flying-sheep, please apply the fix for 1.5.x branch manauly, and next time add the backport label to 1.5.x , as we release from release branches, and that bot help to keep them updated.

## #4095: docs: adapt to new scverse-doc feature
**PR:** #4095 | **Last activity:** 2026-11-05T21:02:25Z
**State:** merged | **Author:** @flying-sheep | **Comments:** 0 | **Created:** 2026-11-05 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4095

Since scverse-doc 0.5, headers above toctrees show in the sidebar: https://github.com/scverse/scverse-doc/pull/85 (except for the page header of course)

Which is great, but means that one needs to place toctrees with care.

This PR fixes the only case where we’re affected here. This PR’s docs should look exactly like the current `latest` but every build with `scverse-doc>=0.5` and without this PR will have the “Background” and “Use cases” user guide subpages appear under a new “Citation” sidebar entry, which isn’t ideal.

## #4091: docs: move to scverse-doc and adopt the shared scverse docs TOC
**PR:** #4091 | **Last activity:** 2026-11-03T14:29:28Z
**State:** merged | **Author:** @Zethson | **Comments:** 6 | **Created:** 2026-11-02 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4091

Switches the docs from sphinx-book-theme to scverse-doc on Sphinx 9 and groups the sidebar into Getting started, Guides, Reference and Project as agreed in scverse/scverse-doc#62, with a new citation page and scvi-tools' yellow accent from the registry.
Dropping the <9 pin removes sphinx-hoverxref, which fails on Sphinx 9, and the Colab launch buttons were a book-theme feature, so both features are gone.

**@Zethson on `docs/index.md`:** Can we please not do this? We've agreed on `Project` for EVERY scverse project and this would be the first exception.

**@ori-kron-wis on `docs/index.md`:** I dont see it in some of the packages' docs, e.g pertpy?

**@ori-kron-wis:** Hey @Zethson ,

Looks good.
I made a few small updates:
  1. Move "Developer documenation" part under "Guides".
  2. move "User Guide" under "Guides"
  3. move the "Models" part (under "User guide") to be under "Reference" only, next to API.
  4. Brough back tutorials filtering option
  5. I brought back the colab and download buttons.

Do you think we should/can apply the same to scviva-tools, scv …

**@Zethson on `docs/index.md`:** Please see here: https://pertpy.scverse.org/en/latest/

Many use `stable` which still shows the old docs. See the TOC issue on scverse-doc for our discussion on the names.

**@Zethson:** @ori-kron-wis with the exception of the rename of `Project` to `General`, yes all of these are great.

Please go ahead and thank you!

**@ori-kron-wis on `docs/index.md`:** Yeah I see it now. ok.

## #4087: fix(distributions): stabilize float32 NB gradient with respect to mu
**PR:** #4087 | **Last activity:** 2026-11-01T14:25:12Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-30 | **Labels:** autotune, cuda tests, optional tests, windows tests, macos tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4087

close https://github.com/scverse/scvi-tools/issues/4086.

Extended the issue for multi-modal models.

## #4082: release: v1.5.2
**PR:** #4082 | **Last activity:** 2026-10-28T10:37:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-28 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4082

## #4077: docs: point spatial and DiagVI tutorial links to scVIVA-Tools
**PR:** #4077 | **Last activity:** 2026-10-25T15:39:10Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-25 | **Labels:** internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4077

## #4075: fix(scbasset): compute training AUROC on CPU when the model is on MPS
**PR:** #4075 | **Last activity:** 2026-10-25T14:40:19Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-25 | **Labels:** macos tests, mps, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4075

close https://github.com/scverse/scvi-tools/issues/4071

## #4073: Use empirical lib size to calculate epsilon in DRVI interpretability
**PR:** #4073 | **Last activity:** 2026-10-23T12:42:27Z
**State:** closed | **Author:** @moinfar | **Comments:** 0 | **Created:** 2026-10-23 | **URL:** https://github.com/scverse/scvi-tools/pull/4073

## #4072: Use empirical lib size to calculate epsilon in DRVI OOD interpretability
**PR:** #4072 | **Last activity:** 2026-10-23T12:36:37Z
**State:** closed | **Author:** @moinfar | **Comments:** 0 | **Created:** 2026-10-23 | **URL:** https://github.com/scverse/scvi-tools/pull/4072

## #4074: Use empirical lib size to calculate epsilon in DRVI interpretability
**PR:** #4074 | **Last activity:** 2026-10-23T12:06:41Z
**State:** closed | **Author:** @moinfar | **Comments:** 0 | **Created:** 2026-10-23 | **URL:** https://github.com/scverse/scvi-tools/pull/4074

## #4066: fix(scanvi): register from_scvi_model datamodule registry as SCANVI so the model can be reloaded
**PR:** #4066 | **Last activity:** 2026-10-22T12:30:50Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-22 | **Labels:** custom_dataloader, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4066

## #4051: fix: SCANVI registry, NB mixture sampling/theta2, MULTIVI protein covariates
**PR:** #4051 | **Last activity:** 2026-10-21T12:18:48Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-07 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4051

- SCANVI.from_scvi_model now honors the `registry` argument instead of always using the scVI model's registry, fixing the datamodule (adata=None) workflow (#4026).
  - NegativeBinomialMixture.sample draws the mixture component per sample in `sample_shape` rather than reusing one draw per batch element (#4027).
  - NegativeBinomialMixture stores `theta2` as a broadcast tensor instead of a tuple, so `sample` and `log_prob` work when it is passed; fix its docstring (#4028).
  - MULTIVI's protein decoder (DecoderADT) now forwards `deep_inject_covariates` to its hidden FCLayers instead of always injecting covariates (#4025). This changes the default protein decoder architecture: previously saved MULTIVI models with protein data will not load.

## #4064: fix(destvi): VampPrior from a normal-prior CondSCVI and on GPU/MPS devices
**PR:** #4064 | **Last activity:** 2026-10-21T12:05:02Z
**State:** closed | **Author:** @MMatinGerami | **Comments:** 1 | **Created:** 2026-10-21 | **URL:** https://github.com/scverse/scvi-tools/pull/4064

Replaces #4052, which closed by accident when I deleted my fork. Same commits, unchanged.

## Problem

`DestVI.from_rna_model` fails for a `CondSCVI` trained with the default prior (`prior="normal"`), the path used when a VampPrior is built with `get_vamp_prior`. Three failures, each hidden behind the previous one:

1. **`KeyError: 'prior'`** when `prior` is not passed to `CondSCVI` explicitly: `from_rna_model` reads `module_kwargs["prior"]`, which only exists if the user set it.
2. **`TypeError: cannot assign 'numpy.ndarray' object to buffer 'mean_vprior' (torch Tensor or None required)`**: `get_vamp_prior` returns numpy arrays and `MRDeconv.__init__` registers them as buffers. This happens on CPU too.
3. Once 2 is fixed, **training on `mps` (and the same pattern on `cuda`) fails with `RuntimeError: Passed CPU tensor to MPS op`**: `qz_prior` is a `MixtureSameFamily` built at `__init__` on the CPU. It is not a module, so `.to(device)` moves the buffers but not the distribution, and the augmentation step mixes devices.

The existing tests only use `prior="mog"`, whose prior comes from the state dict as tensors, so none of this was covered.

Reproduction (scvi-tools 1.5.1 and current `main`, torch 2.14.1):

```python
import numpy as np, anndata as ad
from scvi.model import CondSCVI, DestVI

rng = np.random.default_rng(0)
sc = ad.AnnData(rng.poisson(5, (200, 50)).astype(np.float32))
sc.obs["ct"] = rng.choice(["a", "b", "c"], 200)
st = ad.AnnData(rng.poisson(15, (60, 50)).astype( …

**@ori-kron-wis:** The fix will be part of scviva-tools' next release, as we transferred destVI to this new package.

https://github.com/YosefLab/scviva-tools/compare/Ori-destvi-fix-by-MMatinGerami?expand=1

## #4052: fix(destvi): VampPrior from a normal-prior CondSCVI and on GPU/MPS devices
**PR:** #4052 | **Last activity:** 2026-10-21T08:54:16Z
**State:** closed | **Author:** @MMatinGerami | **Comments:** 2 | **Created:** 2026-10-09 | **URL:** https://github.com/scverse/scvi-tools/pull/4052

## Problem

`DestVI.from_rna_model` fails for a `CondSCVI` trained with the default prior (`prior="normal"`), the path used when a VampPrior is built with `get_vamp_prior`. Three failures, each hidden behind the previous one:

1. **`KeyError: 'prior'`** when `prior` is not passed to `CondSCVI` explicitly: `from_rna_model` reads `module_kwargs["prior"]`, which only exists if the user set it.
2. **`TypeError: cannot assign 'numpy.ndarray' object to buffer 'mean_vprior' (torch Tensor or None required)`**: `get_vamp_prior` returns numpy arrays and `MRDeconv.__init__` registers them as buffers. This happens on CPU too.
3. Once 2 is fixed, **training on `mps` (and the same pattern on `cuda`) fails with `RuntimeError: Passed CPU tensor to MPS op`**: `qz_prior` is a `MixtureSameFamily` built at `__init__` on the CPU. It is not a module, so `.to(device)` moves the buffers but not the distribution, and the augmentation step mixes devices.

The existing tests only use `prior="mog"`, whose prior comes from the state dict as tensors, so none of this was covered.

Reproduction (scvi-tools 1.5.1 and current `main`, torch 2.14.1):

```python
import numpy as np, anndata as ad
from scvi.model import CondSCVI, DestVI

rng = np.random.default_rng(0)
sc = ad.AnnData(rng.poisson(5, (200, 50)).astype(np.float32))
sc.obs["ct"] = rng.choice(["a", "b", "c"], 200)
st = ad.AnnData(rng.poisson(15, (60, 50)).astype(np.float32))

CondSCVI.setup_anndata(sc, labels_key="ct")
m = CondSCVI(sc) …

**@ori-kron-wis:** Hey @MMatinGerami , can you explain why you closed it? seems indeed running with prior either than "mog" fails.

**@MMatinGerami:** Sorry about that, I closed it by accident while cleaning up my forks. I've reopened the same fix as #4064 with the tests unchanged. Thanks for confirming the issue with non-mog priors.

## #4063: Auto backport of pr 4059 on 1.5.x
**PR:** #4063 | **Last activity:** 2026-10-20T10:51:47Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-20 | **URL:** https://github.com/scverse/scvi-tools/pull/4063

## #4058: fix(data): pair pbmc_dataset counts with the right cell on barcode collision
**PR:** #4058 | **Last activity:** 2026-10-20T10:05:55Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-15 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4058

## #4048: fix(cytovi): DE test mode, DA stability/alignment, posterior scale, supplied AnnData
**PR:** #4048 | **Last activity:** 2026-10-11T17:34:44Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-10-06 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4048

- differential_expression: always forward `test_mode` to `_de_core`, not only when `lfc_clipping=True` (#4037)
- log_median: compute log(median(exp(x))) in log space to avoid underflow/overflow producing non-finite DA scores (#4040)
- get_aggregated_posterior: use the standard deviation (sqrt of the returned variance) as the Normal/Student-t component scale (#4034)
- get_aggregated_posterior / get_sample_logprobs: use the supplied AnnData for default indices and query latents instead of the training AnnData (#4035)
- differential_abundance: keep cell names in the result index, align conditions to sample columns by sample id, support groupby equal to the sample key, and raise on invalid sample/condition designs (#4036)

Adds regression unit tests for each fix and changelog entries.

## #3916: ci: update github workflows
**PR:** #3916 | **Last activity:** 2026-10-10T14:00:45Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-12 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3916

## #3914: docs: Adding moving messages for diagvi
**PR:** #3914 | **Last activity:** 2026-10-10T09:30:34Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-12 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3914

## #4020: feat: Extract some methods of DRVI for easier extention + code improvement
**PR:** #4020 | **Last activity:** 2026-10-08T16:04:45Z
**State:** merged | **Author:** @moinfar | **Comments:** 2 | **Created:** 2026-09-14 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4020

Dear scvi-tools team,

This PR builds on #4019 (which adds FCLayers `residual` + `forward(**kwargs)`).

The goal here is to extract methods and organize code chunks so that extensions (which may be contributed back to scvi-tools after becoming stable and wanted by users) are possible without repeating large chunks of code. One example is random reconstruction of genes in decoder where users are allowed to reconstruct 20% of genes in a single pass. Implementing such a feature requires big changes if **kwargs here are not extracted.

Specifically, we break `DRVIModule`, `DecoderDRVI`, `SplitFCLayers` and the interpretability mixin at the points a downstream model actually needs to override, instead of requiring a full copy of `generative`/`forward`:
  - `DRVIModule._decoder_cls` / `DecoderDRVI._fc_layers_cls`: swap in a custom decoder or per-split FC layer class
  - `DRVIModule._compute_px_r_logit`: override how the dispersion logit is resolved
  - `DecoderDRVI._apply_split`: override the latent-to-splits mapping
  - `build_gene_likelihood` (in `_distributions.py`) and `get_direct_effect_of_latent_splits` (in `_interpretability_mixin.py`). pulled out of `generative` and the interpretability mixin into standalone, reusable functions: `generative` and `DecoderDRVI.forward` also accept and thread `**kwargs`, so per-call context (e.g. an encode/decode flag) can reach a subclass's overrides without a new keyword argument.

Note 1: diff will be less once #4019 is merged. …

**@ori-kron-wis:** Hi @moinfar,

While I merged this PR (not released yet), I did take the DRVI scvi-tools tutorial for a test, as we aim to reconstruct the results from before the fix. 2 things came up that I think need additional fixing on your side, both in the drvi-py package plotting functions to support the recent changes:

1. While running with _residuals=True_, I got this weird behavior of the plot_latent_dimension_stats:

<img width="1329" height="641" alt="image" src="https://github.com/user-attachments/assets/b900ef19-9563-458c-96e9-b64e66b45187" />

There shouldn't have been this jump from 50->100. Need to see what's wrong with that. With _residuals=False_ its ok.

2. Regardless of the residual parameter, I started to get this error:

<img width="1336" height="562" alt="image" src="h …

**@moinfar:** Hi @ori-kron-wis

Thanks for testing and raising this! Very important one. I didn't face this issue since I did not update my anndata.
I reproduced both points in this environment: scvi-tools main, drvi-py 0.2.7, scanpy 1.12.4, anndata 0.13.4.

1. Jump in plot_latent_dimension_stats (residual=True)  -> In short: I kept as is
This is expected behavior, which may happen even if residual=False. Dimensions are ranked by reconstruction effect. Vanished dimensions retain a small baseline effect. Consequently, weakly active dimensions (e.g., with rare activity) can rank below the vanished baseline. The x-axis "jump" simply happens because remove_vanished=True hides the vanished block. I think it makes sense to keep this ranking logic as is. But if you see it is too bad experience, I can up …

## #3910: fix: Removed stacked-linear-from-DRVI
**PR:** #3910 | **Last activity:** 2026-10-07T17:31:48Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-09 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3910

## #3909: Fix: autotune github tests workflow
**PR:** #3909 | **Last activity:** 2026-10-07T16:31:45Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-09 | **Labels:** Still Needs Manual Backport, autotune, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3909

## #4025: fix: forward deeply_inject_covariates to MULTIVAE's protein decoder
**PR:** #4025 | **Last activity:** 2026-10-07T12:13:17Z
**State:** closed | **Author:** @VishnuR23 | **Comments:** 1 | **Created:** 2026-09-21 | **URL:** https://github.com/scverse/scvi-tools/pull/4025

## Problem

`DecoderADT.__init__` (in `scvi/module/_multivae.py`) accepts
`deep_inject_covariates` and never uses it. The flag is plumbed all the way from
the public API:

```
MULTIVI(deeply_inject_covariates=...)  ->  MULTIVAE  ->  DecoderADT(deep_inject_covariates=...)  ->  dropped
```

Because `FCLayers` defaults to `inject_covariates=True`, the dropped argument does
not mean "no injection" — it means the protein decoder *always* deeply injects.
So it is the **default** configuration that is wrong:

```python
model = MULTIVI(mdata, n_latent=5, deeply_inject_covariates=False)  # the default

model.module.z_decoder_expression.px_decoder.inject_covariates     # False  (correct)
model.module.z_decoder_accessibility.px_decoder.inject_covariates  # False  (correct)
model.module.z_decoder_pro.py_fore_decoder.inject_covariates       # True   <-- wrong
model.module.z_decoder_pro.sigmoid_decoder.inject_covariates       # True   <-- wrong
model.module.z_decoder_pro.py_back_decoder.inject_covariates       # True   <-- wrong
```

`n_layers_decoder` defaults to `2` and `inject_covariates` only affects layers past
the first, so this is reached by an ordinary default MULTIVI run with protein data:
the protein decoder's hidden layers receive the batch covariates while the RNA and
accessibility decoders' do not. Setting the flag either way produced an identical
protein decoder (5440 parameters in the example above); with the fix, the default
gives 5410 and `deeply_inject_covariates=True` gi …

**@ori-kron-wis:** will be added in https://github.com/scverse/scvi-tools/pull/4051

## #4026: fix: honor the registry passed to SCANVI.from_scvi_model
**PR:** #4026 | **Last activity:** 2026-10-07T12:13:12Z
**State:** closed | **Author:** @VishnuR23 | **Comments:** 1 | **Created:** 2026-09-21 | **URL:** https://github.com/scverse/scvi-tools/pull/4026

## Problem

`SCANVI.from_scvi_model` accepts and documents a `registry` argument:

```
registry
    Registry of the datamodule used to train scANVI model.
```

but the model is constructed as

```python
scanvi_model = cls(adata, scvi_model.registry, **non_kwargs, **kwargs, **scanvi_kwargs)
```

so the caller's `registry` is silently discarded. It cannot reach the model by any
other route either — `_get_init_params` deliberately excludes `adata` and `registry`,
so it is not in `non_kwargs`/`kwargs`.

This is the documented datamodule workflow, and it is written exactly this way in
`tests/dataloaders/test_custom_dataloader.py`:

```python
model_scanvi_from_scvi = scvi.model.SCANVI.from_scvi_model(
    scvi_model=model_scvi,
    adata=None,
    registry=datamodule.registry,
    ...
)
```

In that path the model has no `adata`, so `BaseModelClass.__init__` takes its entire
configuration from the registry (`self.registry_ = registry`, `summary_stats` derived
from it). The scANVI registry is the one with the labels field registered; the scVI
one is not. Using the wrong registry therefore raises:

```python
scvi_model = SCVI(adata=None, registry=registry_scvi)   # datamodule-trained scVI
scvi_model.is_trained_ = True

SCANVI.from_scvi_model(
    scvi_model, unlabeled_category="label_0", labels_key="labels",
    adata=None, registry=registry_scanvi,
)
# KeyError: 'unlabeled_category'
#   from _set_indices_and_labels -> labels_state_registry.unlabeled_category
```

Where it does not r …

**@ori-kron-wis:** will be added in https://github.com/scverse/scvi-tools/pull/4051

## #4027: fix: draw a mixture component per sample in NegativeBinomialMixture.sample
**PR:** #4027 | **Last activity:** 2026-10-07T12:13:08Z
**State:** closed | **Author:** @VishnuR23 | **Comments:** 1 | **Created:** 2026-09-21 | **URL:** https://github.com/scverse/scvi-tools/pull/4027

## Problem

`NegativeBinomialMixture.sample` draws the component indicator **without** the
requested `sample_shape`, and applies `sample_shape` only to the Gamma draw:

```python
mixing_sample = torch.distributions.Bernoulli(pi).sample()        # batch_shape only
mu = self.mu1 * mixing_sample + self.mu2 * (1 - mixing_sample)
gamma_d = _gamma(theta, mu, self.on_mps)
p_means = gamma_d.sample(sample_shape)                            # sample_shape applied here
```

So the component assignment is fixed per batch element and reused for every draw in
the call. The returned samples are not i.i.d. from the mixture, and their marginal
distribution is that of a single component.

With two well-separated components (`mu1=4`, `mu2=200`, `theta1=50`, `pi=0.5`), where
component membership is readable from the value itself:

```
theoretical mixture mean = 102.0   (and .mean returns 102.0)

(a) one call, sample_shape=(20000,)
    mean = 4.0        fraction of draws from component 1 = 1.0     <-- expected ~0.5

(b) 20000 separate sample() calls
    mean = 101.18     fraction from component 1 = 0.5046           <-- correct

(c) sample_shape=(500,) over a batch of 8
    per-element fraction from component 1 = [0.0, 1.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0]
    i.e. every element is locked to one component for all 500 draws
```

(b) shows the per-call logic is correct — only the `sample_shape` path is wrong.

The sibling `ZeroInflatedNegativeBinomial.sample` already does this correctly: it calls
`super …

**@ori-kron-wis:** will be added in https://github.com/scverse/scvi-tools/pull/4051

## #4028: fix: store NegativeBinomialMixture's theta2 as a tensor
**PR:** #4028 | **Last activity:** 2026-10-07T12:13:04Z
**State:** closed | **Author:** @VishnuR23 | **Comments:** 1 | **Created:** 2026-09-21 | **URL:** https://github.com/scverse/scvi-tools/pull/4028

## Problem

`NegativeBinomialMixture.__init__` stores `theta2` as the *tuple* returned by
`broadcast_all`:

```python
if theta2 is not None:
    self.theta2 = broadcast_all(mu1, theta2)   # -> (tensor, tensor)
else:
    self.theta2 = None
```

Every later use treats `self.theta2` as a tensor, so passing a per-component inverse
dispersion breaks the distribution outright:

```python
d = NegativeBinomialMixture(
    mu1=torch.tensor([4.0]), mu2=torch.tensor([200.0]),
    theta1=torch.tensor([50.0]), mixture_logits=torch.zeros(1),
    theta2=torch.tensor([3.0]),
)

d.theta2
# (tensor([4.]), tensor([3.]))

d.sample((4,))
# TypeError: only integer tensors of a single element can be converted to an index
#   from  theta = self.theta1 * mixing_sample + self.theta2 * (1 - mixing_sample)

d.log_prob(x)
# TypeError: can only concatenate tuple (not "Tensor") to tuple
#   from  log_mixture_nb(..., self.theta2, ...)
```

Note also that the broadcast is against the raw `mu1` rather than the already-broadcast
parameters, so even the tensor element would not reliably match the batch shape.

## Fix

Keep only the broadcast `theta2`, and broadcast it against `self.mu1` (already expanded
alongside `theta1`, `mu2` and `mixture_logits`) so it lands on the full batch shape:

```python
self.theta2 = broadcast_all(self.mu1, theta2)[1]
```

Also corrects the `theta2` docstring, which read "Inverse dispersion for component 1"
— a copy of the `theta1` line directly above it.

## Scope

No model in the …

**@ori-kron-wis:** will be added in https://github.com/scverse/scvi-tools/pull/4051

## #4024: fix: only warn about dataloader-redundant args the caller actually set
**PR:** #4024 | **Last activity:** 2026-10-07T12:09:11Z
**State:** closed | **Author:** @VishnuR23 | **Comments:** 0 | **Created:** 2026-09-21 | **URL:** https://github.com/scverse/scvi-tools/pull/4024

## Problem

When a custom `dataloader` is passed to a readout method, scvi-tools warns that
arguments like `indices`/`batch_size`/`n_samples` are redundant. The same loop is
copy-pasted in twelve places and has two defects:

**1. The message reports the argument's value instead of its name.**

```
Using 128 after custom Dataloader was initialize is redundant, please re-initialize with selected 128
```

There is no way to tell from that which argument to remove.

**2. The check is `param is not None`, but several arguments have non-`None` defaults.**

`n_samples` defaults to `1`, so the warning fires on *every* call that passes a
dataloader — even when the caller sets nothing:

```python
dl = model._make_data_loader(adata)
model.get_normalized_expression(dataloader=dl)
# UserWarning: Using 1 after custom Dataloader was initialize is redundant,
#              please re-initialize with selected 1
```

Affected public methods: `get_normalized_expression`, `posterior_predictive_sample`,
`get_likelihood_parameters` (`RNASeqMixin`) and `MRVI.get_normalized_expression`.
`_get_denoised_samples` (`batch_size=64`, `n_samples=25`) emitted two spurious
warnings per call.

## Fix

Replace the twelve copy-pasted loops with a shared `_warn_dataloader_args_ignored`
helper in `scvi/data/_utils.py`, next to the existing
`_validate_adata_dataloader_input`. Each call site passes `(value, default)` per
argument, so an argument is only reported when the caller diverged from the
default, and the mes …

## #4049: perf: remove per-minibatch overhead in data loading and inference
**PR:** #4049 | **Last activity:** 2026-10-07T10:59:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-10-06 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4049

Trimmed port of #4017, plus the crash fix from #4018. Outputs are
  bit-identical before and after.

  - AnnTorchDataset: convert registered covariate DataFrames to NumPy once when data is first materialised, instead of .iloc-slicing every minibatch.
  - auto_move_data / BaseModuleClass.device: read the device from the first parameter instead of building a set over all parameters on every call.
  - get_likelihood_parameters: concatenate the zinb dropout once after the loop instead of on every batch (was quadratic in the number of cells).
  - scrna_raw_counts_properties: convert the COO result of multiply() back to CSR before taking column means.
  - get_normalized_expression(n_samples_overall=..., return_numpy=False): fix the shape-mismatch crash by indexing the returned DataFrame with the resampled cells (RNASeqMixin, CYTOVI, MRVI).

  Benchmark (20k cells x 1200 genes, zinb, covariates, CPU, median of 3):
  differential_expression(mode="change") -45%, one pair -32%,
  get_likelihood_parameters -84%, get_latent_representation -34%,
  get_normalized_expression -20%, training epoch -5.5%.

**@ori-kron-wis on `src/scvi/model/base/_rnamixin.py`:** Valid edge case, but it's pre-existing rather than introduced here: on main the non-n_samples_overall path already labels rows with adata.obs_names[indices] while rows follow the loader's emitted order, so backing AnnData with unsorted indices (or shuffle=True via data_loader_kwargs) already mislabels rows there, and the same assumption holds for every per-cell output method. This PR only fixes the shape crash and follows the existing convention. Tracking the emitted order properly touches all per-cell outputs across models, so I'll open a separate issue for it rather than widen this perf PR.

## #3904: fix: remove local_mode from autotune
**PR:** #3904 | **Last activity:** 2026-10-06T15:31:20Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-08 | **Labels:** autotune, internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3904

## #4018: perf: sample cells before the forward pass in get_normalized_expression(n_samples_overall=...)
**PR:** #4018 | **Last activity:** 2026-10-06T12:54:00Z
**State:** closed | **Author:** @JESUSROYETH | **Comments:** 1 | **Created:** 2026-09-14 | **URL:** https://github.com/scverse/scvi-tools/pull/4018

`get_normalized_expression(n_samples_overall=k)` — used internally by `differential_expression()` — runs the forward pass on every cell in the selection and only afterwards keeps `k` rows. It also crashes with `return_numpy=False`, since the returned `DataFrame` is indexed with the original, unreduced array. `CYTOVI` and `MRVI` define their own copy of the same method with the identical structure, so they get the identical fix.

## Changes

| where | before | after |
|---|---|---|
| `n_samples_overall` + default weights, selection bigger than `k` | forward pass on every cell, `np.random.choice` keeps `k` rows and discards the rest | `np.random.choice` picks the `k` cells first, forward pass runs exactly `k` times |
| selection not bigger than `k`, or `weights="importance"` | dense computation | unchanged — presampling would cost *more* forward calls there, not fewer (measured) |
| `return_numpy=False` | `ValueError: Shape of passed values is (k, n_vars), indices imply (n_obs, n_vars)` | returns a `(k, n_vars)` DataFrame |

Not bit-identical when the fast path applies: the RNG draw order changes, so a fixed seed gives an equivalent but different sample; `differential_expression()`'s ELBO-adjacent numbers don't move.

## Measurements

Introduction tutorial (`heart_cell_atlas_subsampled`, 18641 x 1200), base/patched alternating, median of 5 runs:

| call | NVIDIA L4 (GPU) | Intel Ice Lake (CPU) |
|---|---|---|
| `differential_expression(mode="change")`, 11 cell types | 12.39 -> …

**@ori-kron-wis:** will be solved here: https://github.com/scverse/scvi-tools/pull/4049

## #4017: perf: remove per-minibatch overhead from the data path and the inference forward
**PR:** #4017 | **Last activity:** 2026-10-06T12:53:56Z
**State:** closed | **Author:** @JESUSROYETH | **Comments:** 2 | **Created:** 2026-09-13 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4017

Four places paid Python work once per minibatch (or once per call) that only needs to happen once, or not at all. Nothing changes in the results: the ELBO of the introduction tutorial is the same float on both sides, and the sha256 of `get_latent_representation`, `get_normalized_expression`, `get_likelihood_parameters`, the `differential_expression` DataFrame and a minibatch from `AnnTorchDataset` are identical (19 of 19).

## Changes

| where | before | after |
|---|---|---|
| `AnnTorchDataset.data` / `__getitem__` | covariate DataFrames sliced with `.iloc` on every minibatch: 129 µs of a 214 µs batch fetch | converted to NumPy once, when `data` is first materialised: 3 µs |
| `auto_move_data`, `BaseModuleClass.device` | `{p.device for p in self.parameters()}` on every decorated call (3 per inference minibatch), 22 µs each on the default SCVI | `next(self.parameters()).device`, 1 µs |
| `scrna_raw_counts_properties` | `multiply()` returns COO and `COO.mean(axis=0)` sorts every entry first: 100 ms per DE group | `.tocsr()` before the mean: 13 ms, bit-identical |
| `get_likelihood_parameters` | `np.concatenate(dropout_list)` inside the minibatch loop, quadratic in cells (18 641 cells: 1.19 s) | concatenated once after the loop, like the other two accumulators |

The device set only existed to raise if a module was split across devices, and no module in scvi-tools does that (Lightning moves the `pl_module` as a whole); a real split still fails with PyTorch's own device-mismatch …

**@ori-kron-wis:** Thank you @JESUSROYETH !
I also got 10% speed improvement in the intro tutorial.

I will validate further with other tutorials, but generally I think it safe to have this addition towards next version.

**@ori-kron-wis:** will be solved here: https://github.com/scverse/scvi-tools/pull/4049

## #4036: fix(cytovi): preserve DA cell and sample alignment
**PR:** #4036 | **Last activity:** 2026-10-06T09:11:09Z
**State:** closed | **Author:** @sofoklis326 | **Comments:** 1 | **Created:** 2026-09-23 | **URL:** https://github.com/scverse/scvi-tools/pull/4036

CytoVI's `differential_abundance()` drops cell names when constructing
the aggregated result DataFrame. With the default aggregation function,
results receive an integer index, preventing reliable joins to cell
metadata by cell identifier.

The method also assigns conditions to sample-score columns by position.
This PR explicitly aligns conditions by sample identifier. Although the
current scoring helper normally emits samples in observation order,
explicit alignment makes that relationship independent of column order.

Changes:
- Preserve the sample-score DataFrame's cell index in DA results.
- Align condition labels with score columns by sample identifier.
- Support `groupby` equal to the sample key.
- Reject missing sample or condition labels, conflicting conditions
  within a sample, and fewer than two observed conditions before
  computing posterior scores.
- Preserve the option to return raw sample log probabilities without
  condition metadata.

Validation:
- Added seven regression cases covering cell identities, reordered
  score columns, grouping by sample, invalid sample designs, and
  returning raw scores.
- All seven cases and the existing CytoVI training smoke test pass
  locally on CPU.
- Focused Ruff checks pass.
- Documented the condition requirements and added a changelog entry.

This fix is independent of the other CytoVI fixes proposed separately.

The full upstream CI matrix has not been run locally.

**@ori-kron-wis:** was solved here: https://github.com/scverse/scvi-tools/pull/4048

## #4035: fix(cytovi): use supplied AnnData for posterior and sample scores
**PR:** #4035 | **Last activity:** 2026-10-06T09:11:01Z
**State:** closed | **Author:** @sofoklis326 | **Comments:** 1 | **Created:** 2026-09-23 | **URL:** https://github.com/scverse/scvi-tools/pull/4035

Two CytoVI scoring methods use the training dataset when a different
AnnData is supplied:

- `get_aggregated_posterior()` constructs default cell indices using
  `self.adata.n_obs`. Passing a smaller AnnData can therefore produce
  an out-of-bounds indexing error.
- `get_sample_logprobs()` computes query latent representations without
  forwarding the supplied AnnData. A smaller dataset produces a shape
  mismatch, while a same-sized reordered dataset can silently associate
  scores with the wrong cell names.

This PR uses the validated input AnnData for default cell indices and
forwards it when computing query latent representations.

Validation:
- Added six regression cases covering subset inputs, reordered inputs,
  and Normal and Student-t aggregated posterior components.
- All six cases fail on unmodified upstream and pass with the patch.
- The existing CytoVI training smoke test passes locally on CPU.
- Focused Ruff checks pass.
- Added a changelog entry.

This fix is independent of the aggregated posterior scale correction
proposed separately.

The full upstream CI matrix has not been run locally.

**@ori-kron-wis:** was solved here: https://github.com/scverse/scvi-tools/pull/4048

## #4034: fix(cytovi): use standard deviation for aggregated posterior scale
**PR:** #4034 | **Last activity:** 2026-10-06T09:10:58Z
**State:** closed | **Author:** @sofoklis326 | **Comments:** 1 | **Created:** 2026-09-23 | **URL:** https://github.com/scverse/scvi-tools/pull/4034

CytoVI's `get_aggregated_posterior()` passes the latent posterior variance
returned by `get_latent_representation(return_dist=True)` directly as
the scale of Normal and Student-t components. These distributions
require a scale rather than a variance.

This affects aggregated posterior densities and downstream sample
log probabilities used for differential abundance.

This PR takes the square root of the latent variance before
constructing the mixture components.

Validation:
- Added regression tests for Normal and Student-t components.
- Checked component scales and mixture log densities against independent
  SciPy calculations.
- Both regression cases and the existing CytoVI training smoke test
  pass locally on CPU.
- Focused Ruff checks pass.
- Added a changelog entry.

The full upstream CI matrix has not been run locally.

**@ori-kron-wis:** was solved here: https://github.com/scverse/scvi-tools/pull/4048

## #4037: fix(cytovi): honor DE test mode without clipping
**PR:** #4037 | **Last activity:** 2026-10-06T09:10:56Z
**State:** closed | **Author:** @sofoklis326 | **Comments:** 1 | **Created:** 2026-09-23 | **URL:** https://github.com/scverse/scvi-tools/pull/4037

CytoVI's `differential_expression()` forwards `test_mode` to the DE core
only when `lfc_clipping=True`.

With clipping disabled, the requested test mode is silently ignored.
In particular, the public default `test_mode="two"` falls back to the
underlying computation's default `"three"`. Consequently, disabling
clipping can also change the statistical test being performed.

This PR forwards `test_mode` independently of clipping and removes the
unreachable `kwargs is None` branch, since `**kwargs` is always a
dictionary.

Validation:
- Added five regression cases covering both test modes, both clipping
  settings, and the public default with clipping disabled.
- The three unclipped cases fail on unmodified upstream.
- All five cases and the existing CytoVI training smoke test pass
  locally on CPU.
- Focused Ruff checks pass.
- Added a changelog entry.

This fix is independent of the other CytoVI fixes proposed separately.

The full upstream CI matrix has not been run locally.

**@ori-kron-wis:** was solved here: https://github.com/scverse/scvi-tools/pull/4048

## #4040: fix(cytovi): stabilize log-median probability aggregation
**PR:** #4040 | **Last activity:** 2026-10-06T09:10:52Z
**State:** closed | **Author:** @sofoklis326 | **Comments:** 1 | **Created:** 2026-09-28 | **URL:** https://github.com/scverse/scvi-tools/pull/4040

CytoVI's `log_median()` currently computes:

np.log(np.median(np.exp(x), axis=axis))

The input already contains log probabilities. Exponentiating very
negative values underflows to zero, while very positive values overflow
to infinity. This can produce non-finite differential-abundance scores.

For example, groups with constant log scores of -900 and -880 should
produce a DA difference of -20. The current calculation instead produces
-inf - (-inf), yielding NaN.

This PR selects the central values directly in log space and combines
them using `np.logaddexp`. It preserves the probability-space median
definition for both odd and even sample counts.

Compatibility checks cover aggregation axes, missing values, infinities,
empty reductions, and preservation of the input array.

Validation:
- Added 37 focused test cases.
- On unmodified upstream, 16 cases fail and 21 pass.
- With the fix, all 37 cases pass.
- The existing CytoVI training smoke test also passes locally on CPU:
  38 passing tests in total.
- Focused Ruff and formatting checks pass.
- Added a changelog entry.

This fix is independent of the other CytoVI fixes proposed separately.

The full upstream CI matrix has not been run locally.

**@ori-kron-wis:** was solved here: https://github.com/scverse/scvi-tools/pull/4048

## #3866: feat: Add DRVI
**PR:** #3866 | **Last activity:** 2026-10-05T13:32:14Z
**State:** merged | **Author:** @moinfar | **Comments:** 36 | **Created:** 2026-06-21 | **Labels:** cuda tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3866

## Add DRVI

This PR adds **DRVI** as `scvi.external.DRVI`.

This is a rewrite of #3699, reusing scvi-tools functionality and removing extras as much as possible.

### Design:

`DRVI` now subclasses `scvi.model.SCVI` directly and only changes what is actually different:

- Decoder is replaced by a splitting + additive decoder + pooling (`DecoderDRVI` extends `DecoderSCVI`, `SplitFCLayers` extends `FCLayers`). Disentanglement is induced in the decoder — the latent is reshaped into `n_split_latent` independent groups, each decoded separately, then aggregated.
- Adds log-space likelihood for negative binomial.
- Adds latent stats and interpretability mixins to interpret latent dimensions (plotting functions are removed).
- Reuses everything else from SCVI unchanged: encoder, prior, covariate/batch handling (including `batch_representation="embedding"`), RNASeqMixin, size factors, minified mode, scArches transfer, training via a datamodule, and `setup_anndata`.

To enable the decoder swap without forking `FCLayers`, `scvi.nn.FCLayers` gained a few small overridable seams (`_build_layer`, `_apply_layer`, `_apply_batch_norm`). These are behavior-preserving for existing models (SCVI, ...) —`SplitFCLayers` overrides them to use per-split weights.

### Likelihoods

In addition to scvi's `nb`, `zinb` and `poisson`, DRVI adds log-space nb:

- `pnb` (default of DRVI) — parametrized NB, same mean as `nb` but evaluated in log space via the new
  `LogNegativeBinomial` …

**@moinfar:** The code is ready for review.
Please let me know if you need any further explanation of the code's functionality.

Here are some TODOs in my list that will be issues in the next few days:
- A tutorial is prepared. A PR for that will be created.
- I am still not 100% sure on scArches compatibility. It runs, but extra tests will be added.

After the first iteration of review/changes, I will finally run the DRVI benchmark to make sure it performs the same.

**@ori-kron-wis on `src/scvi/external/drvi/_generative_mixin.py`:** The finally block resets inspect_mode but not the training/eval state. If the module was in train() mode when the generator is consumed (e.g., from a training loop or a test that doesn't call
  model.train() beforehand), it stays in eval mode permanently. Fix: save was_training = self.module.training before eval() and restore with self.module.train(was_training) in finally.

also self.module.fully_deterministic = False  - always, even if it was True before

Is this behavior expected? what about saving/loading models? is this still holds?

**@ori-kron-wis on `src/scvi/nn/_base_components.py`:** The changes are minimal, justified, and safe. But this should go in a separate preparatory PR (Im not sure it is mandatory for this drVI PR, no?)

**@ori-kron-wis on `src/scvi/external/drvi/_model.py`:** while its gene_likelihood="pnb" by default in the module, its "nb" in the model, is it ok?

**@ori-kron-wis on `src/scvi/external/drvi/_base_components.py`:** perhaps better to validate the structure of reuse_weights and raise ValueError if fails

**@ori-kron-wis on `src/scvi/external/drvi/_base_components.py`:** Better to have ValueError with a message than an assert (which is mainly for tests)

**@ori-kron-wis on `src/scvi/external/drvi/_interpretability_mixin.py`:** Better to have ValueError with a message than an assert (which is mainly for tests)

**@ori-kron-wis on `src/scvi/external/drvi/_interpretability_mixin.py`:** if we have a random here, I would also expect the option for a seed in sake of reproducibility, no?

**@ori-kron-wis on `src/scvi/external/drvi/_interpretability_mixin.py`:** is this metric and calculation explained somewhere in the docs?

**@ori-kron-wis (review, commented):** overall looks very good. several few points to think about

**@cvduffy:** Are there any notable differences between this implementation and the drvi-py standalone one? I trained models with drvi-py and am considering whether to re-train with this implementation once it's merged/released. Thanks!

**@moinfar:** Hi @cvduffy,

I'm not changing any of DRVI's logic for the scvi-tools port, which means no retraining will be needed!

I'll also do my best to add a function/snippet in drvi-py for backward compatibility, making it easy to move already-trained models over to the new scvi-tools version (but this may take a bit of time).

**@moinfar on `tests/external/drvi/test_drvi.py`:** @ori-kron-wis
I opened a PR (#3879) to fix this in scvi. When merged, this will be uncommented

**@moinfar on `src/scvi/external/drvi/_base_components.py`:** Validation added.

**@moinfar on `src/scvi/external/drvi/_interpretability_mixin.py`:** Added seed param. sets seed if not none.

**@moinfar on `src/scvi/external/drvi/_generative_mixin.py`:** This scenario does not happen in normal pipelines.
Fixed (revert to initial state in `finally`) to be on the safe side.

**@moinfar on `src/scvi/external/drvi/_model.py`:** Thanks for noticing this. `pnb` should be the default. Fixed.

**@moinfar on `src/scvi/external/drvi/_base_components.py`:** Done.

**@moinfar on `src/scvi/external/drvi/_interpretability_mixin.py`:** Done.

**@moinfar on `src/scvi/external/drvi/_interpretability_mixin.py`:** I've now added extensive explanations and docs for the interpretability mixin.

**@moinfar on `src/scvi/nn/_base_components.py`:** Moved the changes on base components to #3880

I merged that branch here (to keep the tests passing).
So, the changes will still be visible. When that branch is merged, it will go away from here.

**@moinfar (review, commented):** Thanks for reviewing the code.
I addressed all the comments / issues.

**@moinfar:** I will write here if I add or fix anything beyond the above discussions.

The last two commits have these two changes:

Commit e5f40d976194fbfc0971510e7bdc017a255aea15 fixes a bug where splits are multidimensional (minor scenario), and IND interpretability is used. It was not consistent with the directional single-dimension case.

Commit ddb3ba5211028a5d0d456aaa8566e34f2c76ba6d add mean_activation to enforce, for example, non-negativity to the latent space. I decided to also include this feature from the drvi-py since some models (e.g., the one we used for Human Cytokine Dictionary) already impose this.

**@ori-kron-wis:** @moinfar I merged https://github.com/scverse/scvi-tools/pull/3880 and https://github.com/scverse/scvi-tools/pull/3879 after some additions, added some considerations here for dropout rate and size_factor, and uncommented the scarches test function.
Perhaps you will want to take a look at it before we finally merge it.

Besides that, the tutorial is all that is missing now.

**@moinfar on `CHANGELOG.md`:** @ori-kron-wis
Is this change intentional?

**@ori-kron-wis on `CHANGELOG.md`:** you can keep

**@moinfar:** @ori-kron-wis
Thanks for your efforts and for merging the required PRs.
I made a PR for a minimal tutorial: [https://github.com/scverse/scvi-tutorials/pull/539](https://github.com/scverse/scvi-tutorials/pull/539)
All your changes look good to me. I only left one comment.

Only two things from my side:
1. I will run a complete benchmark (should be finished by the end of the week) to make sure this port indeed produces the same output as drvi-py.
2. There is a decision that for DRVI, we anneal KL for max_epoch epochs (compared to the default 400 epochs in scvi-tools). I applied this behavior in the tutorial only (when calling model.train) to keep the changes in scvi-tools minimal. Would you suggest this approach or applying it as below?


```{py}
class DRVI(SCVI, GenerativeMixin, …

**@ori-kron-wis:** > @ori-kron-wis Thanks for your efforts and for merging the required PRs. I made a PR for a minimal tutorial: [scverse/scvi-tutorials#539](https://github.com/scverse/scvi-tutorials/pull/539) All your changes look good to me. I only left one comment.
>
> Only two things from my side:
>
> 1. I will run a complete benchmark (should be finished by the end of the week) to make sure this port indeed produces the same output as drvi-py.
> 2. There is a decision that for DRVI, we anneal KL for max_epoch epochs (compared to the default 400 epochs in scvi-tools). I applied this behavior in the tutorial only (when calling model.train) to keep the changes in scvi-tools minimal. Would you suggest this approach or applying it as below?
>
> ```
> class DRVI(SCVI, GenerativeMixin, Interpretabil …

**@moinfar:** Thanks for the comments. It makes sense to keep changes minimal for now and set n_epochs_kl_warmup manually.

One update: I benchmarked this port against DRVI on drvi-py. It looked good, but the results were not identical. So, in this commit (632ee4860a144ab999e6a990d8061071234ad5d7), I fixed one difference that I missed: decoder should not have dropout. There is still one minor difference in the dispersion initialization that I prefer not to change to be more similar to scvi. But if the results were significantly different, I would change that as well and benchmark again.

I am running the benchmark again and will get back to you soon.

**@ori-kron-wis:** > I am running the benchmark again and will get back to you soon.

Do you think we can push it today or tomorrow? As we want to have it in the new release which is ready.

**@moinfar:** Yes. The branch can be merged.
Thanks for your efforts on this PR.

Details:
The benchmarking has finished. Now, there is no significant difference between `scvi.external.DRVI` and `drvi.model.DRVI`.
After this merge, I will publish a porting utility in drvi-py so users can port their already trained models to this implementation and deprecate the previous one.

**@ori-kron-wis:** @moinfar What about DRVITrainingPlan then? We keep it manually for now?

**@moinfar:** Yes. I think you also suggested keeping it manual. Right? I am totally fine with it.
Or did I misunderstand?

If you prefer the DRVITrainingPlan, I can create it in minutes (already a git patch).

**@ori-kron-wis:** > Yes. I think you also suggested keeping it manual. Right? I am totally fine with it. Or did I misunderstand?
>
> If you prefer the DRVITrainingPlan, I can create it in minutes (already a git patch).

Sorry, yes, there was a misunderstanding - let's add DRVITrainingPlan as its a good practice to have it and it guarantees the correct usage as you described.
I thought you meant an additional change in base scvi, but I guess not.

**@moinfar:** No worries. Thanks for the clarification.
I pushed the patch (22ee41acc3bd691dfd4d71e74002e212e820123b).

**@moinfar:** @cvduffy
This will address your comment: https://github.com/theislab/DRVI/pull/130

## #4019: feat: FCLayers residual and forward kwargs
**PR:** #4019 | **Last activity:** 2026-10-05T11:47:52Z
**State:** merged | **Author:** @moinfar | **Comments:** 1 | **Created:** 2026-09-14 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4019

Dear scvi-tools team,

I am making this PR to add two small, backwards-compatible extensions to `FCLayers`. This allows easier extension of DRVI code without requiring to reimplement/repeat big chunks of code. Both are off/unused by default, so existing callers are unaffected.

- **`residual` option.** Wraps every block except the first in a skip connection, whenever that block's input and output widths match. The first block is always excluded, so the flag needs `n_layers >= 2` to do anything.
- **`forward(**kwargs)`.** Extra per-call context is threaded to the `_apply_layer` and `_apply_batch_norm` hooks. The base layers ignore unknown keywords; a subclass can branch on them (e.g. to change behavior between encode/decode calls without a separate code path).

`SplitFCLayers` (`scvi.external.drvi`), the one `FCLayers` subclass in the repo, picks up `**kwargs` on its own `_apply_layer` / `_apply_batch_norm` overrides so it isn't broken by the new signature.

## Testing

`tests/nn/test_fclayers.py` adds a residual test that checks the full forward against a hand-built reference with skip connections on same-width blocks only.

**@ori-kron-wis:** @moinfar Approved. Thank you.

small point :  because FCLayers.forward now accepts **kwargs, a mistyped keyword is silently ignored instead of raising a TypeError. Its ok, as it is not exposed in the package API top level, and I expect no misuse of this option. It can only be done by a developer writing a new module, which would show up quickly in their own tests.

## #3899: fix: annbatch memory test
**PR:** #3899 | **Last activity:** 2026-10-03T10:30:42Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-05 | **Labels:** custom_dataloader, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3899

## #3806: feat: add harreman for metabolic exchange inference in spatial transcriptomics
**PR:** #3806 | **Last activity:** 2026-09-30T15:02:29Z
**State:** closed | **Author:** @oieretxezarreta | **Comments:** 34 | **Created:** 2026-05-12 | **Labels:** cuda tests, optional tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3806

## Description
This PR adds Harreman (`scvi.external.harreman`), a toolkit for inferring
metabolic exchanges in tissues using spatial transcriptomics data.

## Changes
- Add `scvi.external.harreman` with submodules:
  - `tl` (tools): KNN graph, cell communication, gene pairs
  - `hs` (hotspot): local autocorrelation, local correlation, gene modules
  - `pp` (preprocessing): AnnData setup, interaction database loading
  - `ds` (datasets): Visium and Slide-seq example datasets
  - `pl` (plots): visualization utilities
- Add tests in `tests/external/harreman/` (7/7 passing)
- Add tutorial entry in `docs/tutorials/index_spatial.md`
- Add changelog entry under version 1.4.3

## Related
- Harreman package: https://github.com/YosefLab/Harreman
- Harreman docs: https://harreman.readthedocs.io

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/__init__.py`:** Why do you have a local copy of Hotspot? isnt just using the latest from pip enough? if not, why not update and release a new version of hotspot in pip, so that Harreman and others will use? (major code reuse)

**@ori-kron-wis on `src/scvi/external/harreman/tools/knn.py`:** compute_neighbors_from_distances called with wrong positional args — knn.py:94
  Called as: compute_neighbors_from_distances(adata, distances_obsp_key, n_neighbors, sample_key, verbose)
  Defined as: def compute_neighbors_from_distances(adata, distances_obsp_key="distances", sample_key=None, verbose=False)
  The function accepts 4 args max but receives 5 → TypeError at runtime. n_neighbors is silently passed as sample_key.

**@ori-kron-wis on `src/scvi/external/harreman/tools/knn.py`:** seems that very strict. so you are saying the adata of a user MUST have an und column that is called spot_diameter?or is that inferred automaticaly during the pre process step? (setup_anndata )

**@ori-kron-wis on `src/scvi/external/harreman/preprocessing/anndata.py`:** Because it is mandatory (?) switch the place of it and sample_key which can get a None value by default.

**@ori-kron-wis on `src/scvi/external/harreman/tools/knn.py`:** here for example, spot_diameter is not a parameter to the function, not part of any class that hold it and not inferred otherwise. how can this function run?

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/local_autocorrelation.py`:** passes nonexistent jobs=1 kwarg

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/local_autocorrelation.py`:** passes nonexistent jobs=1 kwarg

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/local_autocorrelation.py`:** not used any where - why add it? other functions behave the same. make sure not to merge redundant code!

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/local_autocorrelation.py`:** if it is supposed to be used somehow, show how at least in a test function - otherwise remove it. same goes to any other function that is not used,

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/modules.py`:** wat is compute_signatures_anndata? what is scvi.external.harreman.vision.signature its not existing anywhere....

**@ori-kron-wis on `src/scvi/external/harreman/tools/knn.py`:** I would create a class from this, so other models can use

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/modules.py`:** but again this whole integrate_vision_hotspot_results is not being used anywhere

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/local_correlation.py`:** whats vals here? how can this be working at all?

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/local_autocorrelation.py`:** the torch device is evaluated at imported time, you dont have to deal with this at all in the code (and it exists in many places here). you can use the same idea from scvi that if you want to select your accelerator/device you do it once on  top level (i.e compute_knn_graph) and this is also why you need to consider to make it a class

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/local_autocorrelation.py`:** is this S3 real?
anyway  scvi-tools convention requires known hashes for all remote data. we cant leave the hash None

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/local_correlation.py`:** again looks like dead code - also clear for redundant comments throughout the codebase

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/modules.py`:** why do you need it inside the loop?

**@ori-kron-wis on `pyproject.toml`:** no need, we install pooch in "file_sharing" namespace. and its mainly for tests/tutorial. if need as a dependency tell me

**@ori-kron-wis on `src/scvi/external/harreman/datasets/datasets.py`:** Created at import time. Lifetime is tied to module GC, not to the function call. this is suitable for tutorials, not codebase of package. All downloaded datasets silently land in the same temp dir and are deleted unpredictably. Use pooch's like in other function we have

**@ori-kron-wis on `src/scvi/external/harreman/datasets/datasets.py`:** so we wont be able to use figshare anymore - need to move to sverse s3 and store there. also scanpy backup_url is ok for tutorials but  pooch is prefered also here.

**@ori-kron-wis on `src/scvi/external/harreman/datasets/datasets.py`:** same as above:
so we wont be able to use figshare anymore - need to move to sverse s3 and store there. also scanpy backup_url is ok for tutorials but pooch is prefered also here.

**@ori-kron-wis on `src/scvi/external/harreman/datasets/datasets.py`:** need to move everything to scverse s3 like we did with rest of external metadata we use

**@ori-kron-wis on `src/scvi/external/harreman/preprocessing/anndata.py`:** applymap deprecated in pandas 2.x — preprocessing/anndata.py:343,346,349,362,366,557,562
  DataFrame.applymap was deprecated in pandas 2.1.0 (use DataFrame.map). Will emit FutureWarning on current pandas, will break on future pandas - we actualy already support pandas 3 so this takes us backwards

**@ori-kron-wis on `src/scvi/external/harreman/preprocessing/anndata.py`:** applymap fix, like above

**@ori-kron-wis on `src/scvi/external/harreman/tools/cell_communication.py`:** applymap fix, like above

**@ori-kron-wis on `src/scvi/external/harreman/tools/cell_communication.py`:** applymap fix, like above

**@ori-kron-wis on `src/scvi/external/harreman/preprocessing/anndata.py`:** can break without warning between AnnData versions. Use out_adata = out_adata[nonzero_mask].copy() instead.

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/__init__.py`:** I dont think we need all hotspot to be added to scvi-tools (it has its own pakcage for that) - just the parts that Harreman needs

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/local_autocorrelation.py`:** why there always bool | None ?  The type should be bool, not bool | None, when the default is False.

**@ori-kron-wis on `src/scvi/external/harreman/hotspot/local_autocorrelation.py`:** unused in file. beware of unused imports (this is soemthing pre-commits should fix for. you)

**@ori-kron-wis on `tests/external/harreman/test_harreman.py`:** Test coverage critically sparse
  Only 7 tests cover
compute_knn_graph variants and basic autocorrelation. None of these are tested:
  - compute_cell_communication / compute_ct_cell_communication
  - create_modules, calculate_module_scores, calculate_super_module_scores
  - extract_interaction_db / database loading
  - datasets.load_* functions
  - preprocessing.setup_deconv_adata

if they are not needed remove those functions, otherwise you will need to add tets for them

**@ori-kron-wis on `src/scvi/external/__init__.py`:** Please change to at least capital H at the beginning  of Harreman

**@ori-kron-wis (review, commented):** Main focus of review:
1. Logic issues in several functions
2. Old legacy syntax in the code
3. Uploading data to scverse S3 and use pooch only
4. Dead code: many functions, redundant imports
5. Not all functions are covered in tests
6. Seems we can do better in object-oriented programming. its all a bunch of functions now with no relation to each other. Classes can help a lot to organize it.

**@ori-kron-wis on `docs/tutorials/index_spatial.md`:** I saw 4 tutorials in harreman docs, is that the only one you consider to add?

## #3880: Fix: Extract some methods from FCLayers for easier inheritance
**PR:** #3880 | **Last activity:** 2026-09-28T11:33:00Z
**State:** merged | **Author:** @moinfar | **Comments:** 0 | **Created:** 2026-06-24 | **Labels:** cuda tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3880

Add _build_layer, _is_linear_layer, _apply_batch_norm, and _apply_layer as overridable hooks so subclasses (e.g. SplitFCLayers in DRVI) can customise layer construction and dispatch without duplicating the forward loop and scArches logic. Store constructor args as instance attributes so _build_layer can reference them.

Also, fix set_online_update_hooks to use [..., dims_to_update] instead of [:, dims_to_update] so the gradient mask works on 3-D weight tensors (as in DRVI decoder).

## #3879: Fix: scArches query mapping for models using a batch embedding
**PR:** #3879 | **Last activity:** 2026-09-28T11:00:58Z
**State:** merged | **Author:** @moinfar | **Comments:** 0 | **Created:** 2026-06-23 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3879

# Summary
In scArches query-to-reference mapping (load_query_data), when the reference model was trained with batch_representation="embedding", the query latent never moved during surgery. One-hot batches were unaffected.

# New Tests

- test_scvi_query_to_reference_mapping: makes sure reference latent stays intact (<1e-4) while the query latent updates (>1e-3); the embedding case asserts the batch embedding grew and is trainable.

- test_scvi_query_to_reference_freezes_reference_embedding_rows: For models with batch embedding, this ensures the reference embedding rows (weights) remain frozen (<1e-8) and only the new query row updates (>1e-3). This test can be removed as it relies on too many implementation details.

# Fix
This fixes it with a one-line change to the online-update freezing logic.

# Details (Root Cause)
During surgery, _set_params_online_update freezes the whole network except a small allow-list of parameters (requires_grad=True only for first-layer FC weights, batchnorm under certain options, etc.). The batch embedding parameter (_embeddings_dict.batch.weight) wasn't on that allow-list, so it was frozen entirely — including the newly added row for the query batch. With that row frozen, the query batch had no learnable representation and the query latent stayed fixed.

# Important note
If a query dataset also contains reference batch categories, those reference embedding rows would receive a gradient. This can also be fixed with a few more line …

## #3893: docs: adding docs messages for spatial models  migration to scviva-tools
**PR:** #3893 | **Last activity:** 2026-09-27T11:30:59Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-29 | **Labels:** cuda tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3893

and fix JE scvi tests for both CPU and GPU

## #3883: feat: Add JointEmbeddingSCVI model
**PR:** #3883 | **Last activity:** 2026-09-27T10:30:35Z
**State:** merged | **Author:** @vals | **Comments:** 2 | **Created:** 2026-06-25 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3883

Hi!

I curated the code from "Improving SCVI for low-count cells through self-supervised augmentation" into a pull request to add the new model class in scvi-tools.

I am working on a tutorial (that is a bit more visual and intuitive than the metrics I used in the paper). I'll PR that to the tutorials repo in a bit.

The summary below was generated by GitHub, and summarizes it nicely:

> Add JointEmbeddingSCVI, a self-supervised SCVI variant that augments the standard ELBO with a cross-correlation objective (CCO) between the embedding of the data and a binomially-thinned view of it, encouraging embeddings that are robust to count dropout/noise. A VICReg-style variance term guards against dimension collapse.
>
> The joint-embedding loss is active only during training; evaluation (get_elbo / get_marginal_ll / get_reconstruction_error) falls back to the standard reweighted ELBO, and so does any minibatch with fewer than two cells.
>
> Contents:
> - src/scvi/module/_joint_embedding_utils.py: binomial thinning, per-cell thinning-probability sampling, cross-correlation and variance losses
> - src/scvi/module/_joint_embedding_vae.py: JointEmbeddingVAE module
> - src/scvi/model/_joint_embedding_scvi.py: JointEmbeddingSCVI model
> - tests/model/test_joint_embedding_scvi.py, tests/module/test_joint_embedding_utils.py
> - docs/api (user + developer) and CHANGELOG entries
>
>

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3734

**@ori-kron-wis:** Hey @vals, Thank you so much for this!

I want to make several changes and have made my own copy of this branch here: https://github.com/scverse/scvi-tools/tree/Ori_joint-embedding-scvi (I can't push to your repo), main changes:
1. The model, module, and utils files were moved to src/scvi/external/joint_embedding_scvi/ as this is an external model, and all relevant paths and indexes were updated. Tests are also under external review now.
2. Updated changelog, reference, model doc, and tutorial links (need to be added as said)
3. Verifying not using gene_likelihood == "normal" when doing use_joint_embedding

Feel free to merge that branch into this one (of course, the tutorial will also need to adapt), or continue there.

## #3884: feat: joint embedding scvi
**PR:** #3884 | **Last activity:** 2026-09-26T15:31:08Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-25 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3884

Ori's revision

## #3748: feat: JointEmbeddingSCVI
**PR:** #3748 | **Last activity:** 2026-09-26T12:00:21Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2026-03-12 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3748

added files from Valentine's repo

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3734

**@ori-kron-wis:** copy of https://github.com/scverse/scvi-tools/pull/3884

## #3885: docs: updated docs of models with ref links
**PR:** #3885 | **Last activity:** 2026-09-26T11:30:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-25 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3885

also imputed several model descriptions

## #3887: fix(resolvi): reduce peak memory during RESOLVI.load()
**PR:** #3887 | **Last activity:** 2026-09-26T11:01:02Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-28 | **Labels:** optional tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3887

## #4038: fix: support for annbatch 0.3
**PR:** #4038 | **Last activity:** 2026-09-24T11:05:37Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-24 | **Labels:** cuda tests, custom_dataloader, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4038

## #4023: Honor TOTALVI protein capture efficiency in public readout
**PR:** #4023 | **Last activity:** 2026-09-23T11:42:30Z
**State:** closed | **Author:** @shaneraphel | **Comments:** 0 | **Created:** 2026-09-17 | **URL:** https://github.com/scverse/scvi-tools/pull/4023

## Summary

`TOTALVI.get_normalized_expression` documents the protein readout as `(1-π)αβ`, where `β` is the learned per-batch capture efficiency. The generative module already forms that product (`py_norm_`). The public method and the posterior-predictive protein rate still multiplied only `(1-π)α`, so a non-unit efficiency never reached the numbers a caller sees.

This reads `py_norm_` for protein rates on both leaves. Mixing stays on `py_`. RNA scales are unchanged.

Fixes #4022

## Test plan

- [ ] With `log_per_batch_efficiency = log 2`, public protein values are twice the current unscaled rates
- [ ] Default unit efficiency is unchanged
- [ ] Posterior-predictive protein rate uses the same scaled foreground

## #3881: fix: support validation set in DestVI training and raise clear errors for unsupported validation in RESOLVI
**PR:** #3881 | **Last activity:** 2026-09-22T12:01:40Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-24 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3881

## #3877: docs: gimvi
**PR:** #3877 | **Last activity:** 2026-09-21T13:01:46Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-23 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3877

close https://github.com/scverse/scvi-tools/issues/1177

## #3871: docs: add within-cluster differential expression example
**PR:** #3871 | **Last activity:** 2026-09-20T14:30:56Z
**State:** merged | **Author:** @joeydufourd | **Comments:** 2 | **Created:** 2026-06-22 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3871

Addresses #1456.

This adds a documentation example showing how to perform within-cluster differential expression using the existing `idx1` and `idx2` arguments to `differential_expression()`.

The example loops over cell types, compares two conditions within each cell type, and concatenates the per-cluster differential expression results.

Checked locally with:

```bash
git diff --check
```

**@ori-kron-wis:** @joeydufourd thank you for the addition.

I think we mostly describe the theory of DE in the file that you changed, like everything else under docs/user_guide/background/, and do not show code parts, so I think it's less relevant to show that example there, which is also a specific use case of running DE.

We usually show code examples as part of a tutorial or as an answer to user questions here or in our discourse forum.

Another place that can show your addition is here: https://docs.scvi-tools.org/en/latest/user_guide/use_case/downstream_analysis_tasks.html (2nd bullet) - we can rewrite this part and show more code examples, so please go ahead and make the changes there.

**@joeydufourd:** Thanks for the guidance! I’ll move the example out of the background/theory section and adapt it into the downstream analysis tasks page instead, around the differential expression use case.

## #3867: fix: mrvi sqrtm_batch to handle new scipy version
**PR:** #3867 | **Last activity:** 2026-09-20T11:00:44Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-21 | **Labels:** optional tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3867

added a link to totalanvi tutorial as well

## #3863: fix: torchmrvi annbatch test
**PR:** #3863 | **Last activity:** 2026-09-16T17:31:52Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-18 | **Labels:** custom_dataloader, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3863

## #3830: refactor(external): share cyclic loader for GIMVI and DIAGVI
**PR:** #3830 | **Last activity:** 2026-09-16T13:01:31Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-02 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3830

## #3786: refactor: Dropping Jax from scvi-tools
**PR:** #3786 | **Last activity:** 2026-09-16T08:00:56Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-04-19 | **Labels:** cuda tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3786

**@ori-kron-wis:** We will need to transform Tangram to Torch before we remove Jax. Afterwards it will also move to scviva-tools @canergen

## #3857: fix: anndata0.14 integration mudata saving bug
**PR:** #3857 | **Last activity:** 2026-09-16T07:01:16Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-06-18 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3857

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3856
close https://github.com/scverse/scvi-tools/issues/3855
close https://github.com/scverse/scvi-tools/issues/3854

## #3821: feat: add rapids singlecell support for cytovi
**PR:** #3821 | **Last activity:** 2026-09-15T16:30:27Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-05-19 | **Labels:** optional tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3821

## #3620: feat: Adding support for Annbatch
**PR:** #3620 | **Last activity:** 2026-09-15T15:31:19Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 18 | **Created:** 2025-11-25 | **Labels:** custom_dataloader, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3620

**@ilan-gold on `src/scvi/model/base/_base_model.py`:** You can also do further validation on whether or not the collection contains data: https://annbatch.readthedocs.io/en/stable/generated/annbatch.DatasetCollection.html#annbatch.DatasetCollection.is_empty because people could provide random zarr paths here that are not actually collections

**@ilan-gold on `src/scvi/model/base/_base_model.py`:** Make this optional? This way people could provide just a `zarr_path` (which maybe should be named `dataset_collection_path` or something) without having to provide input h5ads. The `obs` keys could then work on the existing store.

**@ilan-gold on `src/scvi/model/base/_base_model.py`:** Not sure here, maybe Felix has an opinion.  Your categories for hold-out validation could be spread out across files to begin with - T cells across a bunch of h5ads or something.  In this sense, it might make sense to expose `_load_adata_from_path` with an extra `train` / `val` arg of some sort to the user so they can choose which datasets/categories get loaded.

**@ilan-gold on `src/scvi/model/base/_base_model.py`:** New name?

**@ilan-gold on `src/scvi/model/base/_base_model.py`:** Is there any case where people would want more than one `X` to have for future use - PCA isn't a big deal for scvi, I guess, but maybe a different data representation in `layers`? xxxVI is more opinionated in this respect, so just thinking out load.

**@ilan-gold on `src/scvi/dataloaders/_custom_dataloaders.py`:** Why not
1. to torch csr data structure
2. to gpu
3. to dense
4. then to float
?

**@ilan-gold (review, commented):** High level stuff but overall very good and cool! Happy to help with docs as well!

**@ilan-gold:** @felix0097 please review!!

**@ilan-gold on `src/scvi/model/base/_base_model.py`:** Similarly, would it make sense to allow users to present their own `Loader` objects? I think things like `continuous_covariate_keys` and `categorical_covariate_keys` could be inferred directly from what is present in `obs`.  You could enforce that the `batch` key has a certain name (like `batch`) or that `batch_key` is an argument that can be applied.

**@ori-kron-wis on `src/scvi/model/base/_base_model.py`:** no more than one X. we do have a different layers option. added a test for this.

**@ori-kron-wis on `src/scvi/model/base/_base_model.py`:** We need to leave those open for users; covariates can be anything, really, as well as batch_key. we cant enforce their data

**@ilan-gold on `src/scvi/model/base/_base_model.py`:** Ah, so this I would say is hardcoded in `annbatch`.  We only look in `X` (and this will remain the default although we'll probably allow new arguments when https://anndata.readthedocs.io/en/latest/accessors.html is released). So what you have now makes sense - just put in `X`.

**@ilan-gold on `src/scvi/model/base/_base_model.py`:** My thinking goes that if a user presents a `Loader` with preloaded `obs`:

1. User specificies `batch_key` and `labels_key`, `unlabeled_category` to `scvi` (optionally)
2. Everything that is categorical (checkable by `dtype`) in `obs` outside of the above special keys is a  `categorical_covariate_keys`
3. The numeric keys are `continuous_covariate_keys`

**@ori-kron-wis on `src/scvi/model/base/_base_model.py`:** there can be more metadata which is categorical or cont but users will not want to set it up in their data object.

**@ori-kron-wis on `src/scvi/model/base/_base_model.py`:** that ok - we follow anndata principles

**@ilan-gold on `src/scvi/model/base/_base_model.py`:** Totally agreed, but I think then they should simply not put that metadata in the `Loader` when they load their anndata objects/`DatasetCollection` into the `Loader`. But if you want to make this explicit, also good.

**@ori-kron-wis:** Resolvi annabtch implementation still loads data into memory and can't be based on annbatch, although what was committed here. There is no real gain from it right now; need to think about graph dataloader for it as @canergen suggested.
Can it then be optimized with the annbatch backend? This is what we would expect to be in scviva-tools as a spatial dataloader, @ilan-gold (until we think about a spatialdata loader support)

I will remove those commits from here and put them on a side branch for later use: Ori-annbatch-resolvi

**@ilan-gold on `src/scvi/dataloaders/_custom_dataloaders.py`:** I believe this [has been resolved](https://github.com/scverse/annbatch/pull/144): https://github.com/scverse/annbatch/blob/main/src/annbatch/loader.py#L222-L223

## #3571: model: SENAVAE
**PR:** #3571 | **Last activity:** 2026-09-15T12:36:50Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 10 | **Created:** 2025-10-22 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3571

**@ori-kron-wis on `src/scvi/external/SENADVAE/_model.py`:** Those 2 go-file links and gene_symb file as mandatory inputs to the model will be untrivial to manage, as it doesn't exist for any of the other models. You will have to provide a function that checks for the correctness of those files.
You will have to provide a full description of what those files are and their structure.
You will have to upload such data for the unit-test example.

**@ori-kron-wis on `src/scvi/external/SENADVAE/_model.py`:** I think we can use the generic src/scvi/_settings.py set seed (+ what you added). better than the reuse of code.

**@ori-kron-wis on `src/scvi/external/SENADVAE/_model.py`:** We usually use the VAE suffix to describe the module, not the model. It can be confusing.
How hard is is to change the model name to SENA and the module to SENAVAE

**@ori-kron-wis on `src/scvi/external/SENADVAE/_module.py`:** Betten to have SENAVAE

**@ori-kron-wis on `src/scvi/external/SENADVAE/_model.py`:** can we wrap this whole part of files pre-processing into a util function? It should also check for correctness of files and their structures.
seems that we would only want a function that, given those 3 file links, we will produce  rel_dict, go_map and gos that the model will use, and I want to separate the way to get them from the real init of the model.

**@ori-kron-wis on `src/scvi/external/SENADVAE/_model.py`:** There is more pre-processing here, can it fits in a function elsewhere? We want to keep the setup_anndata function to do just that....

**@ori-kron-wis (review, commented):** Let's have the external folder name in lower case to match other external models.
Add the class model name to the index init file of the external folder.
Add Tutorial(s) to scvi-tutorials
Add model description md file
Add Unit tests (most important)
Add changlog

**@ori-kron-wis:** Hey @aperonalope , what is the status of the PR? Can we expect more commits to it?
Otherwise, could you please go over my comments here, review, and confirm correctness?
We can release it without docs or a tutorial, but they are very important for users to engage with the model.

**@aperonalope:** Hi Ori,

Thanks for checking in.

We’ve found a bug in the current implementation that affects the model’s
behavior, so we’re looking into its impact and working on a fix. Once
that’s resolved and things are stable, we’ll push additional commits to the
PR.

To avoid reviewing against a moving target, I’ll go through your comments
and confirm them after the fix is in and the updated version is available.

We agree that docs and a tutorial will be important for users, and we’ll
plan to tackle those once the core implementation is finalized.

Best,
Alvaro

El mié, 21 ene 2026 a las 8:30, Ori Kronfeld ***@***.***>)
escribió:

> *ori-kron-wis* left a comment (scverse/scvi-tools#3571)
> <https://github.com/scverse/scvi-tools/pull/3571#issuecomment-3776575916>
>
> Hey @ape …

**@ori-kron-wis:** > Hi Ori, Thanks for checking in. We’ve found a bug in the current implementation that affects the model’s behavior, so we’re looking into its impact and working on a fix. Once that’s resolved and things are stable, we’ll push additional commits to the PR. To avoid reviewing against a moving target, I’ll go through your comments and confirm them after the fix is in and the updated version is available. We agree that docs and a tutorial will be important for users, and we’ll plan to tackle those once the core implementation is finalized. Best, Alvaro El mié, 21 ene 2026 a las 8:30, Ori Kronfeld ***@***.***>) escribió:
> […](#)
> *ori-kron-wis* left a comment ([scverse/scvi-tools#3571](https://github.com/scverse/scvi-tools/pull/3571)) <[#3571 (comment)](https://github.com/scverse/scvi-tool …

## #3848: fix: mcp repolink
**PR:** #3848 | **Last activity:** 2026-09-14T13:31:34Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-16 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3848

## #3841: fix:  conftest file changes to work with new pytest
**PR:** #3841 | **Last activity:** 2026-09-12T12:00:38Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-14 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3841

## #4012: fix(cytovi): fix subsample() groupby crash on pandas>=3.0
**PR:** #4012 | **Last activity:** 2026-09-10T08:17:46Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-10 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4012

## #3954: Feat: VIVS: conditional-randomization-test model for gene-level variable selection against niche composition or other obsm responses
**PR:** #3954 | **Last activity:** 2026-09-09T11:35:54Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 5 | **Created:** 2026-08-03 | **Labels:** cuda tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3954

**@PierreBoyeau on `docs/user_guide/models/vivs.md`:** ```suggestion
-   The knockoff sampler's quality (how well the generative VAE models gene expression `p(X)`) is necessary for the p-values returned by VIVS to be calibrated. A poorly fit VAE can inflate false-discovery rates
```

**@PierreBoyeau on `src/scvi/external/vivs/_model.py`:** ```suggestion
        This implementation samples ``z`` a single time per batch and only
        resamples the decoder's noise across MC knockoff draws.
```

**@PierreBoyeau on `src/scvi/external/vivs/_model.py`:** ```suggestion
        `z`/`library` must come from `_encode_for_knockoffs`, called ONCE per batch outside
        the MC loop — only the decoder's `px.sample()` varies across MC knockoff draws.
```

**@PierreBoyeau on `src/scvi/external/vivs/_model.py`:** currently, by default, the model uses all data to compute significance scores. this does not match what is documented in the paper.
I would recommend ensuring that by default, the `adata` that is used by `get_importance`/`get_hier_importance` corresponds to heldout data (i.e., using `self.validation_indices` as indices)

**@PierreBoyeau (review, changes requested):** This PR looks good to me!
I left a few comments.
There are all minor, except for the train/test splitting behavior expected: by default, statistical significance scores should be computed on fresh data.

### Sanity check on synthetic data

I ran the following script, aiming to evaluate to what extend pvalues were calibrated, and true interaction detected, on toy data.

In particular, I considered the following snippet:

```python

"""Assess VIVS calibration on a semi-synthetic scRNA-seq response.

Loads a real PBMC dataset, subsets it to ~10K cells and 500 genes (following
the gene-selection procedure from the VIVS reproducibility code), builds a
synthetic response that is a nonlinear function of a handful of "true" genes
plus Gaussian noise, fits VIVS, and plots the conditional-randomiza …

## #4007: fix(cytovi): avoid nan loss with beta likelihood on merged overlapping panels
**PR:** #4007 | **Last activity:** 2026-09-09T07:30:37Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-09-09 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4007

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/4006

## #3981: Take the MPS CPU detour only when the torch build needs it
**PR:** #3981 | **Last activity:** 2026-09-08T08:40:22Z
**State:** merged | **Author:** @BenjaminDEMAILLE | **Comments:** 19 | **Created:** 2026-09-01 | **Labels:** cuda tests, optional tests, macos tests, mps, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3981

## What this changes

`src/scvi/distributions/_negative_binomial.py` sends Gamma and Poisson to the CPU
whenever the distribution's parameters are on `mps`. That is hardcoded, and the code
says why:

```python
Gamma(concentration=concentration.to("cpu"), rate=rate.to("cpu"))
if on_mps  # TODO: NEED TORCH MPS FIX for 'aten::_standard_gamma'
```
```python
PoissonTorch(l_train).sample().to("mps")
if self.on_mps  # TODO: NEED TORCH MPS FIX for 'aten::poisson'
```

Both TODOs are now stale. `aten::_standard_gamma` gained an MPS kernel in torch 2.12
(pytorch/pytorch#179228) and `aten::poisson` in 2.14 (pytorch/pytorch#173319). On a
current torch, every `NegativeBinomial.sample()` pays two device transfers to reach a
CPU kernel that is no longer the only option.

This makes the detour conditional on what the running build actually provides. Where the
kernel is missing, the behaviour is exactly what it is today.

## Why probe instead of comparing `torch.__version__`

`torch` is an unpinned dependency here (`pyproject.toml`), so this code runs against
whatever the user installed, including builds whose version string a comparison reads
wrongly. A source build reports `2.14.0a0+gitXXXXXXX`, which sorts *below* `2.14.0` and
would disable a kernel that is present; nightlies have the mirror problem. So
`_mps_supports(op)` calls the op once on a one-element `mps` tensor, caches the answer,
and treats `NotImplementedError` as "not available". It is only ever reached from a
distribution whos …

**@ori-kron-wis on `src/scvi/distributions/_negative_binomial.py`:** Please move the 2 new functions to:
scvi/distributions/utils.py and use it from there in the current function

**@ori-kron-wis (review, commented):** @BenjaminDEMAILLE Thank you so much for supporting the MPS/torch integration in scvi-tools and for showing this amazing speed improvement in MPS for torch 2.14
I left a small comment here. Please also add the warning updates from the issue https://github.com/scverse/scvi-tools/issues/3980

I will also test and merge it when Torch releases 2.14

**@BenjaminDEMAILLE on `src/scvi/distributions/_negative_binomial.py`:** Done

**@ori-kron-wis on `src/scvi/distributions/_negative_binomial.py`:** I dont see it, is it pushed?

**@BenjaminDEMAILLE on `src/scvi/distributions/_negative_binomial.py`:** Pushed now in 751af908 - my earlier reply was premature, the commit had not left my machine.

Both functions are now in `src/scvi/distributions/_utils.py` and imported from there. I used `_utils.py` rather than `utils.py` because that module already exists in this package (alongside `_constraints.py`) and holds `subset_distribution` and `DistributionConcatenator`. Happy to rename it to a public `utils.py` if you would rather the distributions helpers be part of the public surface.

The warning rewording from #3980 is in the same commit, in `parse_device_args`, with a CHANGELOG entry under Changed.

**@ori-kron-wis on `src/scvi/distributions/_negative_binomial.py`:** Thank you, _utils.py is fine.

**@BenjaminDEMAILLE:** One question on timing: which release are you aiming this at? I put the CHANGELOG entries under 1.5.1, so let me know if they should move.

I ask because the two halves have different constraints. The warning rewording from #3980 stands on its own and does not depend on any torch version. The sampling change is gated by your plan to test and merge once torch 2.14 is out - though the probe means it is already correct on older builds, where it simply keeps today's CPU detour.

If 1.5.1 goes out before torch 2.14 lands, I am happy to split the warning change into its own PR so it is not held up.

**@ori-kron-wis:** > One question on timing: which release are you aiming this at? I put the CHANGELOG entries under 1.5.1, so let me know if they should move.
>
> I ask because the two halves have different constraints. The warning rewording from #3980 stands on its own and does not depend on any torch version. The sampling change is gated by your plan to test and merge once torch 2.14 is out - though the probe means it is already correct on older builds, where it simply keeps today's CPU detour.
>
> If 1.5.1 goes out before torch 2.14 lands, I am happy to split the warning change into its own PR so it is not held up.

Its fine. 1.5.1 is planned for next week, and torch 2.14 is already out, so Im looking into this now.

**@ori-kron-wis:** @BenjaminDEMAILLE I extended your work to treat all other models/functions to work in MPS with the updated torch version (lots of files and tests, but minor fixes for each)

Can you verify your tests again with this branch?

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3980

**@BenjaminDEMAILLE:** Verified on this branch. M4 Max, macOS 26.6.2, python 3.13.15, torch 2.14.0, run the way `test_mps.yaml` runs it:

```
uvx hatch run test-metal:run-cov -v --accelerator mps --devices auto
  (SCVI_ALLOW_MPS_AUTO=1, PYTORCH_ENABLE_MPS_FALLBACK=1, PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0)

889 passed, 142 skipped
```

Green on the branch as it stood at 4c73605e. Your extension looks right to me on 2.14.

One thing it does not cover, pushed as 6eddffcc. `_mps_supports_lgamma_on_noncontiguous` only checks that `torch.lgamma` does not raise, but the bug `torch_lgamma_mps` exists for is not an exception. On torch 2.10, lgamma on a stride-0 expanded mps tensor returns the right numbers for the first row and `inf` for the replicated ones:

```
x = (torch.rand(1, 4) * 3 + 0.1).to("mps")
torch.lgamma(x.e …

**@ori-kron-wis:** @BenjaminDEMAILLE  Thank you for this additional fix.

I used this branch and ran the introduction tutorial of scvi-tools (https://docs.scvi-tools.org/en/latest/tutorials/notebooks/quick_start/api_overview.html) on a MAC M3 PRO machine, compared CPU vs MPS acceleration timings for the training section of it.

While everything works, as do all tests passes here, the actual performance enhancement is not that great (not more than 10%), way far than running CPU vs CUDA GPU on Linux machine (even a medium GPU is 100% faster) It probably means that there are still CPU fallback.

What do you think of it? Do you see similar results on M4 MAX? Before I merge this branch, I want a proof of the gain of it.

**@BenjaminDEMAILLE:** You are right about the training section, and I think the benchmark is pointing at the wrong thing. Numbers below are M4 Max, 16 cores, torch 2.14.0, the tutorial dataset (18641 x 1200), 20 epochs, machine otherwise idle.

**Training: your 10% is real, and it is not a CPU fallback**

```
                      s/epoch    final ELBO
cpu                    1.239       309.49
mps                    0.976       309.13
```

1.27x, same order as what you saw on the M3 Pro. But it is not a fallback: running the whole training with `PYTORCH_ENABLE_MPS_FALLBACK=0` completes without error, so no op in the training graph is silently going through the CPU. Every remaining `_needs_cpu_detour` call site is in a sampling path (`_vae.py`, `_rnamixin.py`, `_totalvi.py`, `_autozivae.py`, velovi, drvi, `_prep …

**@BenjaminDEMAILLE:** Follow-up on the throughput question, since it turned out to have a fix rather than just an explanation: #3998.

The default Adam path accounts for about 423 of the 916 aten ops a training step issues, and for 17 of its 22 host-device synchronisations, because the single-tensor path reads its step counter back to the host once per parameter. Using the fused implementation where the backend supports it:

```
        default        fused
mps     0.989 s/ep     0.697 s/ep     1.42x
cpu     1.138 s/ep     1.050 s/ep     1.08x
```

ELBO unchanged (309.13 against 309.14). It helps mps far more than cpu, so the mps advantage on the tutorial goes from 1.15x to 1.51x. That is most of the gap you were pointing at, and it is independent of this PR.

That one also fixes `compile=True` leaving `torch._ …

**@BenjaminDEMAILLE:** Closing the loop on the fallback question, since "no op falls back" deserves more than the training loop as evidence. Full suite on this branch with the fallback switch turned off:

```
PYTORCH_ENABLE_MPS_FALLBACK=0
uvx hatch run test-metal:pytest --accelerator mps --devices auto

891 passed, 142 skipped, 0 failed
```

Not one `NotImplementedError`, so on torch 2.14 every op the suite exercises has an MPS kernel and nothing is quietly taking the CPU route. Worth keeping in mind that CI runs with `PYTORCH_ENABLE_MPS_FALLBACK=1`, which would hide exactly this, so a green mps job on its own would not have told you.

Two things that confirm the run is sound rather than accidentally lenient: 891 against the 889 I reported earlier is the regression tests added since, and both `test_datasplitter_ …

**@BenjaminDEMAILLE:** Thanks for taking the time to benchmark it rather than just running the tests.

Two things, and I think only the second one is about this branch.

**On the 10%.** I don't think that number points at a CPU fallback. With the `SCVI` defaults the tutorial uses (`n_hidden=128`, `n_layers=1`, `batch_size=128`), a training step is a pair of 128x2000 by 2000x128 GEMMs plus elementwise work. At that size the Metal backend is bound by per-kernel dispatch latency, not by arithmetic throughput, so most of the wall clock is command submission that the CPU path simply doesn't pay. The CUDA comparison is not like-for-like here: launch overhead there is much lower, and a "medium GPU" on a Linux box is being fed the same tiny matrices. I would expect the MPS/CPU ratio to move a lot with `batch_size` and ` …

**@BenjaminDEMAILLE:** I opened an umbrella tracking issue upstream so this is followable from the torch side: pytorch/pytorch#196192. It lists what the first stack enables on MPS and, in the "Not covered" checklist, exactly which sparse operations still have no Metal kernel — that checklist is the honest answer to "is there still a CPU fallback", at least for the sparse path.

There is also pytorch/pytorch#196190 for one unresolved defect I hit while validating: `mul` on an integer CSR tensor intermittently produces an invalid compressed tensor. It does not affect the dataloader path this PR uses, but I would rather have it on record than discover it later.

**@ori-kron-wis:** @BenjaminDEMAILLE Thanks again for your contribution and detailed explanations!

I confirm that increasing the batch size does reflect the increase the speed in MPS vs CPU, as expected.
I can also confirm that including the fused Adam from the other branch and run compile, It is even more faster (I merged both branches together in order to test it). ELBO is the same for all cases. So a dramatic improvement indeed!

Do you think we should run the MPS CI workflow with PYTORCH_ENABLE_MPS_FALLBACK=0?  With "1" I think it is still faster, but perhaps were missing some checking (might be both options as well).

Any more commits you expect us to do? Do you think we can merge this and the other branch?

**@BenjaminDEMAILLE:** Glad the batch-size sweep reproduced on your side, that settles the latency-bound question.

**On `PYTORCH_ENABLE_MPS_FALLBACK=0` in CI: yes, and I would make it the only setting for that job.**

Worth being precise about what the variable does, because it is easy to read it backwards: `0` is torch's own default, and `1` is opting *into* silent CPU fallback. So the current CI is the permissive configuration, not the strict one.

With `1`, an op that has no Metal kernel quietly runs on the CPU. Results stay correct, the run is slower, and the job stays green. That is exactly the failure mode this whole PR exists to remove, and CI cannot currently see it.

It costs nothing to switch, because the strict setting already passes on this branch:

```
PYTORCH_ENABLE_MPS_FALLBACK=0
891 passed, 142 …

## #4004: ci(windows): enable MSVC cl.exe so torch.compile tests can run
**PR:** #4004 | **Last activity:** 2026-09-08T06:40:19Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-08 | **Labels:** windows tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/4004

## #3998: Use fused Adam where available, and stop torch.compile leaking dynamo state
**PR:** #3998 | **Last activity:** 2026-09-07T08:11:34Z
**State:** closed | **Author:** @BenjaminDEMAILLE | **Comments:** 1 | **Created:** 2026-09-06 | **URL:** https://github.com/scverse/scvi-tools/pull/3998

Two independent changes to `TrainingPlan`. They are in one PR because they touch the
same file; happy to split if you would rather review them separately.

## Where this came from

While answering @ori-kron-wis's question on #3981 about `mps` being only ~10% faster
than `cpu` on the introduction tutorial, I measured the training step rather than
guessing. It is dispatch-bound, not compute-bound:

- one step on a 1200-gene, 128-hidden SCVI model issues **916 aten ops**
- a single elementwise op costs **7.35 us on cpu against 11.14 us on mps**

The cpu figure is the Python and dispatcher floor, which is device-independent, so the
overhead specific to the Metal backend is only about a third of the per-op cost. That is
why the accelerator barely helps at the default `batch_size=128`: the GPU is idle waiting
for work to be dispatched.

Nothing is falling back to the CPU, incidentally. Running the whole training with
`PYTORCH_ENABLE_MPS_FALLBACK=0` completes without error.

## 1. Fused optimizer

The default Adam path accounts for about **423 of those 916 ops**, and for **17 of the 22
host-device synchronisations** per step, because the single-tensor path reads its step
counter back to the host once per parameter. Selecting the fused implementation brings the
step to 493 ops and 5 synchronisations.

Measured on the tutorial dataset (18641 x 1200), 20 epochs, machine otherwise idle,
alternating the two configurations twice to absorb thermal drift:

```
        default        fused
m …

**@ori-kron-wis:** This will be part of https://github.com/scverse/scvi-tools/pull/3981

## #3835: ci: bump codecov-action to v6 and fail CI on upload error
**PR:** #3835 | **Last activity:** 2026-09-06T20:31:12Z
**State:** merged | **Author:** @timtreis | **Comments:** 1 | **Created:** 2026-06-08 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3835

Two changes to every codecov upload step in this repo:

1. **codecov-action -> `@v6`.** Versions below 6.0.2 verify the codecov CLI binary against Codecov's old Keybase key, which they bricked after migrating accounts, so uploads now fail with `Could not verify signature`. `@v6` (= 6.0.2) ships the updated key.
2. **`fail_ci_if_error: true`.** Matches the `cookiecutter-scverse` template default so a broken upload fails CI loudly instead of passing silently.

Ref: https://github.com/codecov/codecov-action/issues/1956

**@ori-kron-wis:** thanks @timtreis !

## #3992: fix(totalvae): validate library_log_vars instead of library_log_means twice
**PR:** #3992 | **Last activity:** 2026-09-06T09:40:34Z
**State:** closed | **Author:** @Anai-Guo | **Comments:** 1 | **Created:** 2026-09-05 | **URL:** https://github.com/scverse/scvi-tools/pull/3992

### What

The `TOTALVAE` argument check ORs `library_log_means is None` with itself:

```python
if not self.use_observed_lib_size:
    if library_log_means is None or library_log_means is None:   # <- library_log_vars
        raise ValueError(
            "If not using observed_lib_size, "
            "must provide library_log_means and library_log_vars."
        )

    self.register_buffer("library_log_means", torch.from_numpy(library_log_means).float())
    self.register_buffer("library_log_vars", torch.from_numpy(library_log_vars).float())
```

The error message names both parameters, and the two lines right below dereference both.

### Why it matters

Constructing `TOTALVAE(..., use_observed_lib_size=False, library_log_means=arr, library_log_vars=None)` passes the guard, then fails four lines later inside `register_buffer` with

```
TypeError: expected np.ndarray (got NoneType)
```

instead of the intended, actionable `ValueError`. Only the mirror case (`library_log_means=None`) is currently caught.

### Prior art in this repo

The same guard is spelled correctly elsewhere, with the identical error message:

* `src/scvi/module/_vae.py:196` — `if library_log_means is None or library_log_vars is None:`
* `src/scvi/external/contrastivevi/_module.py:81` — same

`_totalvae.py` is the only copy that checks one parameter twice.

### Not affected

* `use_observed_lib_size=True` — block is not entered.
* Both provided — guard was false, stays false.
* `library_log_means=None` — gu …

**@ori-kron-wis:** thanks @Anai-Guo I'll merge it in a new PR

## #3991: fix(model): BaseModelClass.view_registry() raises AttributeError on '_registry'
**PR:** #3991 | **Last activity:** 2026-09-06T09:40:31Z
**State:** closed | **Author:** @Anai-Guo | **Comments:** 1 | **Created:** 2026-09-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3991

## Problem

`BaseModelClass.view_registry()` cannot run — it raises before printing anything past the version line:

```
AttributeError: 'SCVI' object has no attribute '_registry'
```

`view_registry()`, `view_setup_method_args()` and `update_setup_method_args()` on `BaseModelClass` are adapted copies of the `AnnDataManager` methods of the same names, but the adaptation was only partial. `AnnDataManager` keeps the registry in `self._registry` and its fields in `self.fields`; `BaseModelClass.__init__` stores the registry as `self.registry_` (`_base_model.py:154`/`160`) and has no `fields` attribute at all. Four call sites were left pointing at the manager's names:

| line | current | problem |
|---|---|---|
| `_base_model.py:1615` | `self.view_setup_method_args(self._registry)` | `self._registry` doesn't exist — **and** `view_setup_method_args(self)` takes no argument any more (its docstring still documents the removed `registry` parameter) |
| `_base_model.py:1621` | `AnnDataManager._get_summary_stats_from_registry(self._registry)` | `self._registry` doesn't exist |
| `_base_model.py:1622` | `self._get_data_registry_from_registry(self._registry)` | neither the attribute nor the method exists on the model |
| `_base_model.py:1627` | `for field in self.fields:` | `fields` is an `AnnDataManager` attribute |
| `_base_model.py:1730` | `self._registry[_SETUP_ARGS_KEY].update(...)` | same slip in `update_setup_method_args()` |

Every other method in the same block already uses `self …

**@ori-kron-wis:** thanks @Anai-Guo I'll merge it in a new PR

## #3995: fix(model): resolve BaseModelClass.view_registry  AttributeError and align _registry/registry access
**PR:** #3995 | **Last activity:** 2026-09-06T09:40:10Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-09-06 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3995

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/pull/3991
close https://github.com/scverse/scvi-tools/pull/3992

## #3993: fix(data): handle nullable-string-array var index encoding when reading h5ad for annbatch
**PR:** #3993 | **Last activity:** 2026-09-06T07:44:40Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-06 | **Labels:** cuda tests, custom_dataloader, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3993

## #3989: Fix: MPS crash in multiVI
**PR:** #3989 | **Last activity:** 2026-09-03T11:38:02Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-03 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3989

## #3987: fix(data): retry transient connection errors when downloading built-in datasets
**PR:** #3987 | **Last activity:** 2026-09-02T15:50:27Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-02 | **Labels:** internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3987

## #3985: fix(data): drop duplicated cd4_t_helper batch in purified_pbmc_dataset
**PR:** #3985 | **Last activity:** 2026-09-02T11:31:52Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-09-02 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3985

closes https://github.com/scverse/scvi-tools/issues/3984

## #3840: feat: supporting sparse mode in DataSplitter
**PR:** #3840 | **Last activity:** 2026-09-02T08:03:00Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-11 | **Labels:** cuda tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3840

## #3831: fix: scviva differential duplicates genes
**PR:** #3831 | **Last activity:** 2026-09-01T15:31:13Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-06-03 | **Labels:** optional tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3831

## #3967: feat: perturbations tutorial indexing
**PR:** #3967 | **Last activity:** 2026-08-17T11:57:59Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-08-12 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3967

## #3962: fix: crash extending batch categories with missing values at query time
**PR:** #3962 | **Last activity:** 2026-08-17T11:55:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-08-09 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3962

## #3968: docs: Adding link to pertpy's scgen
**PR:** #3968 | **Last activity:** 2026-08-16T11:47:35Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-08-16 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3968

## #3816: Fix: list of metrics to be recorded in autotune as well as removal of MLX from CUDA installation
**PR:** #3816 | **Last activity:** 2026-08-15T12:00:11Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-05-17 | **Labels:** autotune, macos tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3816

close https://github.com/scverse/scvi-tools/issues/3814
close https://github.com/scverse/scvi-tools/issues/3815

## #3789: fix: differential abundance and aggregated posterior computations
**PR:** #3789 | **Last activity:** 2026-08-11T16:31:50Z
**State:** merged | **Author:** @lordy5 | **Comments:** 1 | **Created:** 2026-04-22 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3789

Fixes:
- Use the original anndata for aggregated posterior computation, not the subset of the anndata. All cells in a sample should be considered when computing the aggregated posterior (up to num_cells_posterior)
- Update the tests accordingly
- Correctly pass scales into torch distributions, not variances. get_latent_representation returns variances, not scales, while the aggregated posterior code previously expected scales, and so accidentally passed variances into torch distributions (Normal and Student's T expect scales instead)

**@ori-kron-wis:** @lordy5, please remove the redundant .vscode or .claude

## #3811: feat: support for rapids singlecell in scvi-tools
**PR:** #3811 | **Last activity:** 2026-08-11T16:30:51Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-05-13 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3811

## #3575: Model: DiagVI (new)
**PR:** #3575 | **Last activity:** 2026-08-10T13:33:22Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 45 | **Created:** 2025-10-27 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3575

**@canergen on `pyproject.toml`:** Do you need geomloss? It doesn't seem to be actively maintained.

**@WinterHannah on `pyproject.toml`:** Hi Can, at the moment we rely on geomloss to compute the unbalanced optimal transport loss component. However, we are working on another approach based on [POT](https://github.com/PythonOT/POT), which is more actively maintained.

**@ori-kron-wis:** Hey @WinterHannah , what is the status of the PR? Should we expect more commits to it?
We can release it without docs or a tutorial, but they are very important for users to engage with the model.

**@WinterHannah:** Hi @ori-kron-wis, I’ll be making a few commits to add documentation and a tutorial. It should take about a week at most!

**@ori-kron-wis on `src/scvi/utils/_metrics.py`:** Please put this function under the diagvi utils function as it is only used by it under the tutorials. its not a generic metric for all scvi-tools. then, revert the __init__.py of utils and update the tutorials import links

**@ori-kron-wis on `src/scvi/distributions/_lognormal.py`:** We would like to save additional code and reuse as much as possible. scvi-tools models that are torch-based use torch.distributions.LogNormal.
On one hand, keeping it will be consistent with the rest of the distributions you added, but since this class is not used in the rest of the code, except the inheritance of ZeroInflatedLogNormal (in this file), I think we can remove it and inherit torch.distributions.LogNormal in ZeroInflatedLogNormal and apply the required changes there. Then update the init & tests files accordingly.

**@ori-kron-wis on `src/scvi/distributions/_lognormal.py`:** as said in the previous review comment, inherit based torch.distributions.LogNormal and adjust

**@ori-kron-wis on `src/scvi/distributions/_gamma.py`:** See the comment on lognormal. Basically, we want to save code and reuse, if we have already implemented Gamma in torch, remove this implementation and inherit it in ZeroInflatedGamma and adjust (this is the only place in codebase that is used).

**@ori-kron-wis on `src/scvi/distributions/_gamma.py`:** See the comment before. Inherit Gamma from torch, adjust and update init and tests

**@ori-kron-wis on `src/scvi/distributions/__init__.py`:** I feel that there is a major addition to the distribution folder, and I can see why, but:

1. There are some implementations (LogNormal, Gamma) that are not used anywhere in the code but in the local inheritance, and for those implementations, there are already parent torch equivalents that we already use in the codebase, so it's better to just use them and adjust. It will just save a lot of code lines and test functions.
2. If we still want this addition, I would put it in a separate PR (+ more tests).
3. I prefer to be based on torch updates/upgrades over a local nuance.

@canergen any other thoughts?

**@ori-kron-wis on `CHANGELOG.md`:** you can move the changelog to the latest version

**@ori-kron-wis on `src/scvi/external/diagvi/_module.py`:** do we need to divide by *nvar as well?, won't it reduce it dramatically to practically 0?

**@ori-kron-wis on `src/scvi/external/diagvi/_module.py`:** verify the logits part - one is .log() that other is .exp() and you substract?

**@ori-kron-wis on `src/scvi/external/diagvi/_module.py`:** Isn't already at the device after init?

**@ori-kron-wis on `src/scvi/distributions/_lognormal.py`:** all other places have support = constraints.nonnegative, but here its positive. is it ok?

**@ori-kron-wis on `src/scvi/external/diagvi/_utils.py`:** is the model runs for both GPU and CPU alike?

**@ori-kron-wis on `src/scvi/external/diagvi/_model.py`:** is it 1 by default on purpose? in other models it is much lower

**@ori-kron-wis on `src/scvi/external/diagvi/_model.py`:** you meant 2048, right?

**@ori-kron-wis on `tests/external/diagvi/test_diagvi.py`:** is there a test to validate the functionality of: predict_celltype, posterior_predictive_sample scarches, semi-supervised training,  minification, DE & DA (new in latest version) in diagvi? those will probably be used/tried by users

**@ori-kron-wis (review, commented):** Impressive work, everyone involved. See my several comments for review.

**@ori-kron-wis on `docs/user_guide/models/diagvi.md`:** We will need to add installation instructions, as for Diagvi, we have special dependencies (geomloss,torch_geomerics) not part of the default of scvi tools.
So, in order to use that, we need to install scvi-tools[diagvi], as recalled

**@ori-kron-wis on `src/scvi/distributions/_lognormal.py`:** Won't just using the LogNormal above with log1p function (in the generative part) be enough to save more code? Alternatively, add a "p" parameter with a default 0 (potentially 1) and use one of the classes only.

**@ori-kron-wis on `pyproject.toml`:** need to have scvi-tools[jax] into diagvi list as it uses it (see non-jax failed testings)

**@michelta00 on `src/scvi/utils/_metrics.py`:** We have moved the function to the diagvi utils and have updated the corresponding init.py and tutorial imports.

**@michelta00 on `src/scvi/distributions/_lognormal.py`:** We have removed the LogNormal class and ZeroInflatedLogNormal now inherits from the torch distribution.

**@michelta00 on `src/scvi/distributions/_lognormal.py`:** ZeroInflatedLogNormal now inherits from torch.distributions.LogNormal. We have also adapted the parameter naming due to a mismatch between scale in torch.distributions.LogNormal and our former implementation. It now follows the Normal class in _normal.py with scale denoting the standard deviation and normalized_mu the normalized mean.

**@michelta00 on `src/scvi/distributions/_gamma.py`:** We have removed the Gamma class and have adjusted inheritance.

**@michelta00 on `src/scvi/distributions/_gamma.py`:** ZeroInflatedGamma now inherits from torch.distributions.Gamma.

**@michelta00 on `src/scvi/distributions/__init__.py`:** I agree. We have adapted the distributions to your comments (see my answers on your comments). Is there anything else regarding the addition to the distribution folder you think should be adjusted?

**@michelta00 on `src/scvi/external/diagvi/_model.py`:** Yes!

**@michelta00 on `src/scvi/distributions/_lognormal.py`:** We now removed the LogNormal class and let ZeroInflatedLogNormal inherit from torch.distributions.LogNormal. We would therefore keep Log1pNormal as it is. Do you agree with that, or would you rather implement a more general LogNormal class with a "p" parameter?

**@michelta00 on `CHANGELOG.md`:** Done!

**@michelta00 on `src/scvi/external/diagvi/_module.py`:** We have tested different approaches, including kl warmup as done in many other models in scvi-tools, and our current approach worked best empirically.

**@michelta00 on `src/scvi/external/diagvi/_module.py`:** You are right, thanks for catching that! We changed the NegativeBinomial initialisation and now use the (mu, theta) parameterisation correctly translating decoder outputs to distribution parameters.

**@michelta00 on `src/scvi/external/diagvi/_model.py`:** Yes, it is on purpose, and we have checked convergence of DiagVI with early stopping in place.

**@michelta00 on `tests/external/diagvi/test_diagvi.py`:** There are tests covering predict_celltype, posterior_predictive_sample, and semi-supervised training. DiagVI currently does not support scArches or minification, but we plan to add that support in the future (which requires some adaptation due to DiagVI’s multi-adata / multi-modality structure). The same applies to DE and DA.

**@michelta00 on `pyproject.toml`:** I think the issue is that the non-jax workflow does not install the diagvi extras since it does not install scvi-tools[tests] but scvi-tools[autotune,hub,mlflow,file_sharing,regseq,parallel,interpretability]. I have added diagvi in test_linux_nonjax.yml, which should resolve the issue.

**@WinterHannah on `docs/user_guide/models/diagvi.md`:** I added a note to the user guide!

**@ori-kron-wis on `src/scvi/distributions/__init__.py`:** No its fine like this, and a good addition now. Hopefully, other models can use it also.

**@ori-kron-wis on `tests/external/diagvi/test_diagvi.py`:** OK. It's fine like this; we will add any capability down the road when needed.

**@ori-kron-wis on `docs/user_guide/models/diagvi.md`:** Thanks. This might change in the future, if we put them as mandatory dependencies

**@ori-kron-wis on `pyproject.toml`:** I will tend to this

**@ori-kron-wis on `src/scvi/distributions/_lognormal.py`:** It's fine, probably enough for most cases in sc.

**@michelta00 on `src/scvi/external/diagvi/_module.py`:** We have changed the graph handling slightly, which resolves this issue.

**@michelta00 on `src/scvi/external/diagvi/_utils.py`:** Similar to above, the updated graph handling resolves this.

## #3805: Fix: grouped-label classification when use_labels_groups=True need to use logits =false.
**PR:** #3805 | **Last activity:** 2026-08-10T13:00:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2026-05-11 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3805

close https://github.com/scverse/scvi-tools/issues/3804

**@ori-kron-wis on `src/scvi/module/_scanvae.py`:** @codex address this issue

**@ori-kron-wis on `src/scvi/module/_scanvae.py`:** @codex address this issue

## #3803: fix: updates for mudata, scarches tests for anndata 13
**PR:** #3803 | **Last activity:** 2026-08-10T12:01:05Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-05-10 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3803

## #3797: feat: Add mudata support for TOTALANVI
**PR:** #3797 | **Last activity:** 2026-08-10T11:01:08Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-05-04 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3797

## #3799: 🐛 fix: set LD_LIBRARY_PATH for Kubernetes GPU compatibility
**PR:** #3799 | **Last activity:** 2026-08-10T11:00:49Z
**State:** merged | **Author:** @FloWuenne | **Comments:** 3 | **Created:** 2026-05-06 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3799

On Kubernetes (GKE, EKS, AKS), the NVIDIA device plugin allocates GPUs via CDI and does not set NVIDIA_VISIBLE_DEVICES. Without it, the nvidia-container-runtime skips libcuda.so injection, causing torch.cuda.is_available() to return False even when a GPU is allocated.

GKE always mounts driver libraries at /usr/local/nvidia/lib64 regardless. Setting LD_LIBRARY_PATH to include that path lets PyTorch find libcuda.so without relying on runtime injection.

The existing value is preserved so HPC module systems (which manage their own LD_LIBRARY_PATH via `module load cuda`) are not affected.

An alternative fix is to rebase the image on nvidia/cuda:12.x-runtime-*
instead of python:3.12. NVIDIA base images set LD_LIBRARY_PATH and
NVIDIA_DRIVER_CAPABILITIES correctly out of the box, making the container
work on Kubernetes without any workaround.

To reproduce:
Run scvi-tools on GKE with nvidia.com/gpu: 1 — model.to_device(0)
raises RuntimeError: Found no NVIDIA driver on your system.
Works on local Docker because --gpus all bypasses the CDI mechanism.

**@ori-kron-wis:** Thanks @FloWuenne, that makes a lot of sense to add.
Will it work in other K8S systems? (EKS, AKS) Not just GKE?

> An alternative fix is to rebase the image on nvidia/cuda:12.x-runtime-* instead of python:3.12. NVIDIA base images set LD_LIBRARY_PATH and NVIDIA_DRIVER_CAPABILITIES correctly out of the box, making the container work on Kubernetes without any workaround.

Can you suggest the fix in this case?

**@FloWuenne:** The fix I suggested should work on all k8s systems @ori-kron-wis . Appending the ENV variable should also make sure it doesn't break systems where the LD_LIBRARY_PATH is already set by the cuda libraries.

The alternative as mentioned would be to build off base cuda to make sure this is all included by default but I can understand if you want the GPU build to be as close as possible to the cpu build in terms of setup.

**@ori-kron-wis:** Reverted as it made problems in our GitHub actions self hosted CUDA stations; Well reconsider again in the future

## #3958: fix: methylvi mudata updates
**PR:** #3958 | **Last activity:** 2026-08-04T12:27:50Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-08-04 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3958

## #3952: fix: defer requests import in scvi.hub._url to point of use
**PR:** #3952 | **Last activity:** 2026-07-29T07:37:03Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-29 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3952

## #3778: refactor: Warning messages for scviva tools spatial models in scvi-tools
**PR:** #3778 | **Last activity:** 2026-07-29T07:02:32Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-04-12 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3778

## #3629: Fix: batch size setting problem in ContrastiveVI
**PR:** #3629 | **Last activity:** 2026-07-29T07:01:40Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-11-30 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3629

close https://github.com/scverse/scvi-tools/issues/3626

**@ori-kron-wis:** Also added  `or settings.batch_size` in case batch_size is not set inside data loaders, for all models.

Consider to set the same batch_size for all models by default (right now, it varies between models, from 64 to 512)

## #3341: fix: getting protein probabilities in multivi
**PR:** #3341 | **Last activity:** 2026-07-29T07:01:24Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-20 | **Labels:** multivi, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3341

close https://github.com/scverse/scvi-tools/issues/3335

## #3586: fix: torch mrvi inference on gpu
**PR:** #3586 | **Last activity:** 2026-07-29T07:01:05Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-11-09 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3586

## #3720: tests: adding scheduled flag to work only from scverse/scvi-tools repo
**PR:** #3720 | **Last activity:** 2026-07-29T07:00:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-22 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3720

added and && github.repository == 'scverse/scvi-tools' to github scheduled workflow to run only from scverse/scvi-tools repo

## #3613: fix: reduce number of default mc_samples in DE so vmap will work for pytorch MRVI with GPU
**PR:** #3613 | **Last activity:** 2026-07-29T06:59:54Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-11-20 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3613

## #3712: fix: in mlflow, add index to tables for better aggregations and visualizations
**PR:** #3712 | **Last activity:** 2026-07-29T06:59:29Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-12 | **Labels:** on-merge: backport to 1.4.x, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3712

Also added support for multiGPU validation metrics logging

## #3920: ci: update mlflow/windows tests and dockerfile
**PR:** #3920 | **Last activity:** 2026-07-29T06:59:08Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-07-19 | **Labels:** Still Needs Manual Backport, windows tests, mlflow, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3920

**@ori-kron-wis:** Also updated RTD tutorials main page

## #3579: Feat: Adding get_normalized_expression to mrvi in torch
**PR:** #3579 | **Last activity:** 2026-07-29T06:58:46Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2025-10-29 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3579

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3546

**@ori-kron-wis:** The only changes in get_normalized_expression for mrvi in torch are:
- library_size is set to "latent" by default, return_mean is set to False.
- inference_kwargs gets "use_mean" and "mc_samples" as keys (instead of just "n_samples")
- in case of n_samples == 1 (mc_samples in practice), need to deal with extra dim in mrvi's inference_outputs & generative_outputs

## #3756: fix: use persistent=False for n_obs_per_sample buffer in TorchMRVAE to avoid state_dict conflict on load of custom dataloader module
**PR:** #3756 | **Last activity:** 2026-07-29T06:58:36Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-03-21 | **Labels:** custom_dataloader, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3756

**@justjhong (review, approved):** Thanks!

## #3420: refactor: remove DEPRECATED SaveBestState class
**PR:** #3420 | **Last activity:** 2026-07-29T06:58:18Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-07-10 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3420

**@ori-kron-wis:** Also removed `EXPERIMENTAL` from different places which are already +1yr into production

## #3708: fix: update for the resolvi IS again
**PR:** #3708 | **Last activity:** 2026-07-29T06:58:05Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-11 | **Labels:** optional tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3708

## #3543: Fix in non multiGPU training to have history saved in memory, and not on disk by default
**PR:** #3543 | **Last activity:** 2026-07-29T06:57:56Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-09-25 | **Labels:** cuda tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3543

## #3931: docs: Update changlog
**PR:** #3931 | **Last activity:** 2026-07-29T06:56:52Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-21 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3931

## #3691: Fix: case of loading a minified adata into a non-minified-model
**PR:** #3691 | **Last activity:** 2026-07-29T06:56:13Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2026-01-28 | **Labels:** hub, private tests, optional tests, internet tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3691

**@ori-kron-wis on `src/scvi/model/base/_base_model.py`:** @codex address that feedback

**@ori-kron-wis:** @codex address that feedback

## #3944: fix: GitHub withholds repo Actions secrets (CODECOV_TOKEN) from workow runs triggered by dependabot[bot]
**PR:** #3944 | **Last activity:** 2026-07-29T06:55:46Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-28 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3944

## #3498: feat: mrVI backend parameter for torch or jax implementation
**PR:** #3498 | **Last activity:** 2026-07-29T06:55:33Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-09-03 | **Labels:** on-merge: backport to 1.3.x, optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3498

Adding a MRVI class wrapper to torchmrvi and jaxmrvi and having all functionality working, using a backend parameter

## #3501: feat: add a checkpoint to trainer fit
**PR:** #3501 | **Last activity:** 2026-07-29T06:55:21Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 5 | **Created:** 2025-09-07 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3501

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3500

**@ori-kron-wis:** @alehuerta1 , can I ask you to kindly add a unit test to support your case, as currently, I only added the general model save/load checkpoint using this addition. I understood you would like to dig in into the optimizer state.

**@marianogabitto:** Ori,
   I believe  there is no additional unit test for it, to be sincere, we just passed a saved checkpoint. We are good as it is. What were you thinking on us adding?

Best,
M

**@ori-kron-wis:** We already have a SaveCheckpoint class in scvi-tools for those cases (you can see it [here](https://github.com/scverse/scvi-tools/pull/3501/files#diff-36666f7fb1d6479c683ac9a7d5025a42b6cb821f7959c5c3727baefcf66b78ea)), which inherits ModelCheckpoint and adds more capabilites.
What is the benefit for this addition we are doing here? as currently it is almost the same like what we already have.
Show in a unit test that its adds the capabilities you need, and more than that, adding the unit test will make sure your new case won't break with future developments.
Otherwise, if theres no difference, why not using SaveCheckpoint we have now?

**@alehuerta1:** ok I will add a unit test to check for optimizer and scheduler states

## #3534: test: fixing lamin tests
**PR:** #3534 | **Last activity:** 2026-07-29T06:54:42Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-09-16 | **Labels:** custom_dataloader, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3534

## #3728: release: Prepare for release 1.4.2
**PR:** #3728 | **Last activity:** 2026-07-29T06:54:24Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-25 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3728

## #3950: fix: defer huggingface_hub import in scvi.hub to point of use
**PR:** #3950 | **Last activity:** 2026-07-29T06:53:52Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-29 | **Labels:** hub, private tests, internet tests, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3950

## #3923: docs: taking care of docstring for methylvi and other RTD errors fixes
**PR:** #3923 | **Last activity:** 2026-07-29T06:53:26Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-20 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3923

## #3733: fix: scvi-hub tests
**PR:** #3733 | **Last activity:** 2026-07-29T06:53:09Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-26 | **Labels:** private tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3733

## #3925: docs: update to RTD
**PR:** #3925 | **Last activity:** 2026-07-29T06:53:00Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-07-20 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3925

**@ori-kron-wis on `docs/conf.py`:** @codex address that feedback

## #3743: tests: change download files from github repo of scvi-data to scverse s3
**PR:** #3743 | **Last activity:** 2026-07-29T06:52:33Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-03-08 | **Labels:** autotune, internet tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3743

## #3927: fix: saving mudata with ray autotune
**PR:** #3927 | **Last activity:** 2026-07-29T06:52:20Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-20 | **Labels:** autotune, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3927

## #3935: docs: Update docs with recent changes and RAPIDS comments
**PR:** #3935 | **Last activity:** 2026-07-29T06:51:58Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-07-22 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3935

## #3667: refactor: Changing figshare storage to SCVERSE S3
**PR:** #3667 | **Last activity:** 2026-07-29T06:51:48Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2026-01-08 | **Labels:** internet tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3667

**@ori-kron-wis:** @codex address that feedback

**@ori-kron-wis on `src/scvi/data/_built_in_data/_loom.py`:** @codex address that feedback

## #3752: ci: Update for codecov definitions with carry‑forward flags.
**PR:** #3752 | **Last activity:** 2026-07-29T06:51:13Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-03-17 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3752

## #3651: Fix: checkpointing for TOTALVI
**PR:** #3651 | **Last activity:** 2026-07-29T06:51:00Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-12-18 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3651

close https://github.com/scverse/scvi-tools/issues/3650

## #3561: Fix: Update totalvi legacy load function with new state_dict parameters
**PR:** #3561 | **Last activity:** 2026-07-29T06:50:40Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-10-19 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3561

In order to deal with log_per_batch_efficiency

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3557

## #3556: Fix: Elaborate on exception during training start crash
**PR:** #3556 | **Last activity:** 2026-07-29T06:50:16Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-10-16 | **Labels:** jax, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3556

## #3461: Fix: tileDB custom dataloader model with covariates, save and load
**PR:** #3461 | **Last activity:** 2026-07-29T06:50:01Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-08-11 | **Labels:** custom_dataloader, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3461

close https://github.com/scverse/scvi-tools/issues/3460

## #3766: docs: updated for mlx
**PR:** #3766 | **Last activity:** 2026-07-29T06:49:45Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-04-03 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3766

**@ori-kron-wis:** Added general updates to RTD following its update

## #3121: feat: add get_normalized_expression to more models
**PR:** #3121 | **Last activity:** 2026-07-29T06:49:37Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 17 | **Created:** 2025-01-05 | **Labels:** Still Needs Manual Backport | **URL:** https://github.com/scverse/scvi-tools/pull/3121

add this down stream analysis function to several models which don't have it yet

**@canergen on `src/scvi/external/cellassign/_model.py`:** Is CellAssign intended for these functions? I would remove it here.

**@canergen on `src/scvi/module/_mrdeconv.py`:** This doesn't really make sense. Please remove VAEmixin from DestVI

**@canergen on `src/scvi/external/gimvi/_module.py`:** this is wrong. px needs to be the distribution like Poisson or NB.

**@canergen on `src/scvi/model/_destvi.py`:** this is not supported. only supported in destvi-v2.

**@canergen on `src/scvi/module/_mrdeconv.py`:** it is actually fully ignored.

**@canergen on `src/scvi/module/_peakvae.py`:** I prefer it if it is the same. so change to px here.

**@canergen on `src/scvi/module/_vaec.py`:** keep it to x_ to be consistent with other models.

**@canergen (review, approved):** see additional requests.

**@ori-kron-wis on `src/scvi/external/gimvi/_module.py`:** the idea (with every model change in this branch) is to make each model already compatible to the get_norm function we have in rnaseqmixin, which sometimes means changing the generative function return keys (in this example from 'px_r' to 'px'). Otherwise, we will have to create a unique get_norm function for each model separately, and I tried to avoid that, as signature is all fine, except this key.
There is no change in what is the 'px_r' of gimvi, if that what you meant

**@ori-kron-wis on `src/scvi/module/_mrdeconv.py`:** yes I disable the use of it but Its still there for the same reason of supporting functions signatures.

**@ori-kron-wis on `src/scvi/model/_destvi.py`:** its here only for it to work with rest of changes (esp mrdeconv), the get_norm is deprecated.
there is no intention to start the logic of batch_key here.

**@ori-kron-wis on `src/scvi/module/_peakvae.py`:** it was originally 'p', changed now to 'px' - but this goes under changing the peakvi model signature

**@ori-kron-wis on `src/scvi/module/_vaec.py`:** ok. this was actually a bug in the log transform

**@canergen on `src/scvi/module/_peakvae.py`:** Yes, we should change the name everywhere to px for consistency.

**@canergen on `src/scvi/model/_destvi.py`:** You should not expose it as a function argument. It should be handled in mrdeconv. Same for other models. The user expects an effect if it is exposed.

**@canergen on `src/scvi/external/gimvi/_module.py`:** I get it, but px is the generative distribution. You should define it here (negative binomial of scale and px_r. You should not just store something under this value.

**@ori-kron-wis on `src/scvi/model/_destvi.py`:** ok, yes make sense

## #3038: feat: Mudata support for MultiVI
**PR:** #3038 | **Last activity:** 2026-07-29T06:48:20Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 18 | **Created:** 2024-11-06 | **Labels:** multivi | **URL:** https://github.com/scverse/scvi-tools/pull/3038

Added mudata support for MULTIVI + tests

**@canergen on `src/scvi/model/_multivi.py`:** Is this the check for MuData that we use throughout the code in e.g. totalVI. We should wrap it in a helper function then.

**@canergen on `src/scvi/model/_multivi.py`:** Why is this removed?

**@canergen on `src/scvi/model/_multivi.py`:** This should be default. Deprecation warning for anndata should be added and tutorial executed using MuData.

**@canergen on `tests/model/test_multivi.py`:** I'm confused about the batch_key. Does is need to be set up with modalities.

**@ori-kron-wis on `tests/model/test_multivi.py`:** the batch_key under modalities actually tells which modality stores batch_key in its obs data.
so for example:

```
    MULTIVI.setup_mudata(
        mdata,
        rna_layer="counts",
        protein_layer=None,
        batch_key="batch",
        modalities={
            "rna_layer": "rna_subset",
            "protein_layer": "protein",
            "batch_key": "rna_subset",
        },
    )
```

the batch is here: mdata.mod["rna_subset"].obs["batch"]

**@ori-kron-wis on `src/scvi/model/_multivi.py`:** OK. will add a deprecation warning for both this and toalvi.
Tutorial wise, maybe we will do it like in totalvi, adding the setup_mudata part on top of what already existed (otherwise write it from scratch) - this will be a different PR

**@ori-kron-wis on `src/scvi/model/_multivi.py`:** fixed

**@canergen on `src/scvi/model/_multivi.py`:** correct: supposed and removed

**@canergen on `src/scvi/model/_totalvi.py`:** I think for TOTALVI, we should deprecate it, but without announcing that it will be removed in 1.4. For MultiVI, it's a bad solution, while for TOTALVI, it's actually quite okay'ish to use obsm.

**@ori-kron-wis on `src/scvi/model/_multivi.py`:** fixed

**@ori-kron-wis on `src/scvi/model/_totalvi.py`:** alright.

**@canergen on `CHANGELOG.md`:** Remove Experimental. If we deprecate setup_anndata it is stable and the recommended way.

**@canergen on `tests/model/test_multivi.py`:** Let's skip the muon testing requirement and use this also for the RNA+ATAC test?

**@canergen on `tests/model/test_multivi.py`:** I don't get this test. We should test all functions with mdata2

**@canergen on `tests/model/test_multivi.py`:** Same here all tests with mdata2

**@canergen (review, approved):** Please check whether we need muon.

**@canergen on `CHANGELOG.md`:** Remove this from the PR. It shouldn't be part of 1.2.X, whereas the rest of the commit should.

**@canergen on `tests/model/test_multivi.py`:** This needs to be fixed. Call other functions with mdata2

## #3053: Fix: distributed sampler for multi GPU
**PR:** #3053 | **Last activity:** 2026-07-29T06:48:08Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 15 | **Created:** 2024-11-25 | **Labels:** Still Needs Manual Backport, on-merge: backport to 1.3.x, multiGPU tests | **URL:** https://github.com/scverse/scvi-tools/pull/3053

Update for the dataloader in case of distributed sampler

close https://github.com/scverse/scvi-tools/issues/3047

**@ori-kron-wis:** CUDA-distributed tests work locally, but not from the runner, we need to make it work

**@canergen on `tests/dataloaders/test_dataloaders.py`:** Remove the comment that it works on all systems

**@canergen on `tests/dataloaders/test_dataloaders.py`:** Shouldn't it be assert here?

**@canergen on `tests/model/test_scanvi.py`:** Shouldn't this be in another test all together?

**@canergen on `tests/model/test_scvi.py`:** Same here. Just have one test for ddp and not in the test_scvi thing.

**@canergen on `src/scvi/dataloaders/_samplers.py`:** Still necessary?

**@canergen on `src/scvi/dataloaders/_concat_dataloader.py`:** Do we still need this? Drop_last should have the same effect?

**@canergen on `src/scvi/dataloaders/_ann_dataloader.py`:** What kwargs are missing here?

**@canergen (review, approved):** LGTM. See minor comments.

**@ori-kron-wis on `tests/dataloaders/test_dataloaders.py`:** fixed

**@ori-kron-wis on `tests/model/test_scanvi.py`:** ok

**@ori-kron-wis on `tests/model/test_scvi.py`:** ok

**@ori-kron-wis on `tests/dataloaders/test_dataloaders.py`:** So, there is no such thing as a CUDA flag and I dont want the test to fail on a CPU run, and there are several other such this. Most of tests are both for CPU and GPU. I dont want to divide, except here which are specifically testing on a multi GPU machine.

**@ori-kron-wis on `tests/model/test_scvi.py`:** we can add a label multi-gpu to test those kind of tests

**@ori-kron-wis:** multi gpu tests not working in the runner, but do locally, will continue with this in scvi tools v1.3 to work with other models

## #3822: feat: Implementation of Tangram in torch
**PR:** #3822 | **Last activity:** 2026-07-29T06:42:05Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-05-20 | **URL:** https://github.com/scverse/scvi-tools/pull/3822

## #3937: ci: limit gh cache
**PR:** #3937 | **Last activity:** 2026-07-29T06:41:22Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-07-26 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3937

**@Zethson:** Could you please wait with that PR please till we have https://github.com/scverse/scvi-tools/pull/3607 in so that we don't have merge conflicts? I can then ensure that this PR can be merged. Thanks!

## #3032: feat: continuous, embedded covariates re-injected during training
**PR:** #3032 | **Last activity:** 2026-07-29T06:40:36Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 25 | **Created:** 2024-10-27 | **URL:** https://github.com/scverse/scvi-tools/pull/3032

Added other covariates types (continuous, embedded) to be able to reinjected, and not just to the input layer

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3021

**@Hrovatin on `src/scvi/nn/_base_components.py`:** Please remove this docstring part  - I only added it as info for implementing the change.

**@Hrovatin on `src/scvi/nn/_base_components.py`:** I changed the forward parametrization from `(x, *cat_list)` to `(x,cat_list,cont)` - so this will break with other `Modules` using `FCLayers` by passing `cat_list` in expanded `*` format. So either the parametrization here needs to be fixed or the use of `FCLayers` elsewhere.

**@Hrovatin on `src/scvi/nn/_base_components.py`:** See my comment in https://github.com/scverse/scvi-tools/issues/3021

**@ori-kron-wis on `src/scvi/nn/_base_components.py`:** Thanks. I thought I would be able to finish this in one shot for all models, but its a bit more complex than I thought. So, I'll be focusing on scvi and scanvi for now only.

**@ori-kron-wis:** This kind of change requires touching the module for each model. I don't think there is anywhere around it. Its risky and this is why I implemented it only for scvi &  scanvi at the moment (maybe others will work also but I didn't test thoroughly). the rest of the changed modules are mainly things in function headers and placeholders to able to cope with the major changes in base_components (i.e cont_cov is usually None and cant be injected to their hidden layers).

To summarise we have 2 parameters to think of:
- deeply_inject (bool): covariates (continuous or categorial whether being encoded or not) are always injected to the first layer. If this parameter is True they will also be injected to the hidden layer of the encoder/decoder.
- encode_covariates (bool): this is only relevant …

**@Hrovatin on `src/scvi/module/_vae.py`:** I think here batch_rep should be also concat to cont_covs to be treated as continuous covariate no?

**@Hrovatin on `src/scvi/module/_vae.py`:** Why do you always concatenate continous cov to expression instead of handling them separately as a covariate (sam as for one-hot)?

**@Hrovatin on `src/scvi/nn/_base_components.py`:** This is not used anywhere?

**@Hrovatin on `src/scvi/nn/_base_components.py`:** `encode_covariates` and `batch_representation` are used in Module (e.g. vae) for handling of covariates not here

**@Hrovatin on `src/scvi/nn/_base_components.py`:** I do not think you should check `batch_representation` here - if `n_cat_list` is not empty the covariates need to be accounted for here irrespective of what `batch_representation`  is - as the `batch_representation` is used in Module to determine if batch will be added to the cat list or not. So the input cat cov list will already contain batch if it is not embedded ,besides other cat covariates

**@Hrovatin on `src/scvi/nn/_base_components.py`:** This should be also removed and only kept in Module

**@Hrovatin on `src/scvi/nn/_base_components.py`:** this should be done irregardless of what is batch representation for all covariates that were passed as categorical

**@Hrovatin:** @ori-kron-wis I think there are things that need to be fixed as per my review comments. To summarise:
I think the behaviour should be as follows:
- Module passes to layers expression, continuous covariates (can be None), and categorical covariates that need to be one-hot encoded (can be empty list)
- Module is the one that decides if batch will be embedded and concatenated to continuous covariates or added to the categorical list
- Layers should not check how the batch is encoded as their init params already tell the number of continous/categorical covariates as determined by the Module.
- The layers then either inject covariates (continuous and one-hote encoded categorical) into all layers or only add to the first one. - So Module should not be concatenating continuous covariates to …

**@canergen on `src/scvi/external/methylvi/_module.py`:** Can you add the None as an argument in line 148. It makes it cleaner where it comes from.

**@canergen on `src/scvi/external/methylvi/_module.py`:** This is throughout this PR.

**@canergen on `src/scvi/module/_multivae.py`:** Here it's correct.

**@canergen on `src/scvi/module/_multivae.py`:** We shouldn't remove the self.encode covariates check.

**@canergen on `src/scvi/module/_multivae.py`:** why is this hard-coded?

**@canergen on `src/scvi/module/_peakvae.py`:** only if encode covariates

**@canergen on `src/scvi/module/_scanvae.py`:** please explain.

**@canergen on `src/scvi/module/_scanvae.py`:** no this is independent of cont_covs

**@canergen on `src/scvi/module/_scanvae.py`:** this to independent of cont_covs

**@canergen on `src/scvi/module/_vae.py`:** I would prefer to keep all seperated. So you could do deep injection of the batch embedding or covariate.

**@Hrovatin on `src/scvi/module/_vae.py`:** That also sounds good as loong as all can be injected

## #3754: feat: add shared memory for DDP data deduplication
**PR:** #3754 | **Last activity:** 2026-07-28T10:44:34Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-03-19 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3754

## #3702: Feat: Asymmetric n_layers for  encoder/decoder
**PR:** #3702 | **Last activity:** 2026-07-28T10:15:35Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-02-08 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3702

close https://github.com/scverse/scvi-tools/issues/3698

**@ori-kron-wis:** Only VAE has this change for now

## #3823: feat: scVI-X release
**PR:** #3823 | **Last activity:** 2026-07-28T09:37:23Z
**State:** open | **Author:** @canergen | **Comments:** 27 | **Created:** 2026-05-22 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3823

Do not merge or review yet.

**@canergen:** @ori-kron-wis code can be checked.

**@ori-kron-wis on `tests/external/scvix/test_scvix.py`:** Results are not equal (only tests failure now), I guess, because of resampling of the minified model, you will need to tweak rtol and atol (increase - but how much?)

**@ori-kron-wis on `src/scvi/external/scvix/_model.py`:** typo?

**@ori-kron-wis on `src/scvi/external/scvix/_module.py`:** if mask is None (default), what are mod_1 and mod_2? it will break.
also seems that this is the case cause line 661 invokes mmd with mask==None
its probably not covered in tests

**@ori-kron-wis on `src/scvi/external/scvix/_model.py`:** I guess you will want to put you pre-print title here

**@ori-kron-wis on `src/scvi/external/scvix/_model.py`:** Shouldn't it be 0 by default to match _trainingplans.py?

**@ori-kron-wis on `src/scvi/train/_trainingplans.py`:** if loss -> 0 , this expression goes to inf , was that the intention?

**@ori-kron-wis on `tests/external/scvix/test_scvix.py`:** should you try to do something with adata4?

**@ori-kron-wis on `docs/user_guide/models/scvix.md`:** need to add

**@ori-kron-wis on `docs/user_guide/models/scvix.md`:** Doc file exists but is unreachable via navigation.
Need to add a link to docs/user_guide/index.md

**@ori-kron-wis on `src/scvi/external/scvix/_model.py`:** not sure what it is.... double verify (or have a test...)

**@ori-kron-wis on `src/scvi/external/scvix/_module.py`:** if encode_covaraites if False, what is self.batch_representation_encoder? might not be utilized later on, but still need a value for this model registry (later save/load etc)

**@ori-kron-wis on `src/scvi/utils/_docstrings.py`:** not used...

**@ori-kron-wis on `src/scvi/external/scvix/_model.py`:** do we need to check assert in the runtime code? It will not tell anything.
 I suggest otherwise to check if condition, and plot an Error message

**@ori-kron-wis on `src/scvi/external/scvix/_module.py`:** again, better to add a runtime error/warning message

**@ori-kron-wis on `src/scvi/nn/_base_components.py`:** function name misleading as its says 2D, but runs 1D?

**@ori-kron-wis on `src/scvi/train/_trainingplans.py`:** did we validate TotalVI functionality? multivi? There are parameter changes here (perhaps we can encode for scviX but return to previous values otherwise)

**@ori-kron-wis on `src/scvi/train/_trainingplans.py`:** another parameter change, how di dit affect other adversarial models?

**@ori-kron-wis on `src/scvi/external/sysvi/_module.py`:** not in favor of changing api of other modules.

**@ori-kron-wis on `src/scvi/external/sysvi/_base_components.py`:** not in favor of changing api of other modules.

**@ori-kron-wis on `src/scvi/nn/_base_components.py`:** this is still here, but you changed the API (why?) - my suggestion is to revert to n_cont and update scvi_x and not vice versa

**@ori-kron-wis on `src/scvi/nn/_base_components.py`:** again changing api here that affects other models - not in favor - better to change scvi-x internaly

**@ori-kron-wis (review, commented):** I think the api changes in core function (trainingplans and base_components) are not really needed and we can avoid most of it by changing it internally in scvix module, thus, without affect other models.

For the changes in adversarial_classifier - it affect other models for sure (totalvi, gimvi) - are we certain they are ok?

**@ori-kron-wis on `src/scvi/external/gimvi/_task.py`:** a change made to cope with api changes. need to verify

**@ori-kron-wis on `src/scvi/external/sysvi/_base_components.py`:** a change made to cope with api changes. but in this case I think we can revert and change scviX api

**@ori-kron-wis on `src/scvi/module/_multivae.py`:** a change made to cope with api changes. need to verify

**@canergen on `src/scvi/external/scvix/_model.py`:** Instead of only transform_batch for generation, we want to be able to transform_assay (so conditional generation for another assay)

## #3607: refactor: use the scverse cookiecutter template
**PR:** #3607 | **Last activity:** 2026-07-28T09:32:53Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 10 | **Created:** 2025-11-18 | **Labels:** autotune, hub, cuda tests, private tests, custom_dataloader, optional tests, internet tests, windows tests, macos tests, mlflow, on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3607

Aligns the repository with the [scverse cookiecutter template](https://github.com/scverse/cookiecutter-scverse) v0.8.0 and tracks it in `.cruft.json`, so future template changes arrive as automated pull requests.

Closes #3600.

## Packaging

- `dev`, `test` and `doc` dependencies move from `[project.optional-dependencies]` to PEP 735 `[dependency-groups]`. The `tests`, `test`, `editing`, `dev`, `docs` and `docsbuild` extras are gone; the feature extras (`autotune`, `cuda`, `hub`, `rapids`, …) stay.
- Every test suite is now a hatch environment in `pyproject.toml`: the `hatch-test` matrix for the default suite, plus `test-cuda`, `test-metal`, `test-dataloaders` and `test-resolution` for the opt-in ones. `pyproject.toml` is the single point of truth — CI runs exactly what `hatch test` runs locally.
- `nvidia-nccl` moved from ad-hoc CI steps into the `cuda`/`cuda13` extras, and `session-info2` was added as a dependency because the new issue form asks reporters for its output.

## CI

- `build.yml` → `build.yaml`, `test_linux.yml` → `test.yaml`, `release.yml` → `release.yaml`, with the template's contents: hatch-driven, `permissions:` blocks, actions pinned by digest, and an `alls-green` check so branch protection needs a single required job.
- The ten specialized workflows were renamed off the `test_linux_*` prefix and rewritten to run through the hatch environments above. Their triggers and label gating are unchanged.
- The release workflow creates the tag with `gh release cre …

**@Zethson (review, changes requested):** I think that's a start but there's more. I still think that the better way would be to recreate the project from scratch but if this is easier for you, we should ensure that we do it right.

1. What about the issue templates?
2. What about the hatch test set up?
3. What about the whole CI set up? Yours differs greatly from the template and I'm a bit surprised at the number of workflows that you have.
4. The pre-commit setup needs tons of updates, please.
5. The whole configuration of the linters as well -> please also update the pyproject.toml
6. The RTD setup needs updates
7. There's probably more that I missed...

**@Zethson:** @ori-kron-wis where are we with this PR? Should we have an agent finish it? I'd love to see a full version merged.

**@ori-kron-wis:** > @ori-kron-wis, where are we with this PR? Should we have an agent finish it? I'd love to see a full version merged.

Do we have an agent for this specific task? If so, sure, let's run it.

**@Zethson:** Not yet. I can take care of this as it pains me that this isn't done yet. I'll ping you when I'm done.

**@Zethson:** @ori-kron-wis there might still be minor docs issues but I'll fix these. Generally, you can already have a look now, please. I know it's a lot of changes but I'm confident that this will help contributions and generally the software quality of scvi-tools (not saying it bad was but the new automations are nice)

**@ori-kron-wis:** @Zethson, note I updated the tutorials sub-module on main (after recent mergers on scvi-tutorials). Please update it here (currently in conflict and we need to see the updated docs renders)

**@Zethson:** @ori-kron-wis updated the submodule. Please have a look. Thank you!

**@ori-kron-wis:** Because of so many changes, well have to test everything

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/pull/3937

**@Zethson:** Looks like everything is green 🚀

## #3933: fix: emit warnings that were silently discarded
**PR:** #3933 | **Last activity:** 2026-07-22T07:25:29Z
**State:** merged | **Author:** @jissen706 | **Comments:** 1 | **Created:** 2026-07-21 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3933

### Problem

Several places in the codebase construct a `Warning(...)` object as a **bare
statement**:

```python
if param is not None:
    Warning(  # <-- constructs a Warning and throws it away; nothing is shown
        f"Using {param} after custom Dataloader was initialize is redundant, ..."
    )
```

Instantiating a `Warning` (or any subclass) does nothing on its own — the object
is immediately discarded, so the intended user-facing warning **never fires**.
The author clearly meant `warnings.warn(...)`. This affects, among others:

- redundant `indices`/`batch_size`/`n_samples` passed alongside a custom
  dataloader (`RNASeqMixin`, `VAEMixin`, `SemisupervisedTrainingMixin`, `MRVI`),
- `SemisupervisedTrainingMixin.get_ranked_features` called without an
  attributions matrix ("Missing Attributions matrix"),
- the SCANVI custom-dataloader sampler notice,
- legacy GIMVI loading when no saved AnnData is found,
- `TrainingPlan` extra-metric shape / module-training-state notices.

### Fix

Replace every bare `Warning(...)` statement (20 of them across 6 files) with a
proper `warnings.warn(msg, UserWarning, stacklevel=settings.warnings_stacklevel)`
call, matching the convention already used throughout the codebase. Behavior is
otherwise unchanged — the only difference is that the warnings are now actually
emitted. (I also dropped a redundant `"Warning: "` prefix from one message.)

### Tests

Adds `tests/test_warnings.py`:

1. `test_no_bare_warning_statements` — an AST scan asse …

**@ori-kron-wis:** Approved. Thank you!

## #3921: docs: render de_silent docstring placeholder in model methods
**PR:** #3921 | **Last activity:** 2026-07-20T07:40:02Z
**State:** merged | **Author:** @jissen706 | **Comments:** 1 | **Created:** 2026-07-19 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3921

### Problem

Several public model methods use the `%(de_silent)s` docstring template
placeholder (defined in `scvi/utils/_docstrings.py` and registered in the
`de_dsp` processor) but are **not** decorated with `@de_dsp.dedent`. As a
result the placeholder is never substituted, and the literal string
`%(de_silent)s` is rendered in the docstrings and the online API reference
instead of the `silent` parameter description.

Reproducer:

```python
import scvi
print(scvi.model.SCVI.get_normalized_expression.__doc__)
# ...
#         return_numpy
#             ...
#         %(de_silent)s        <-- literal placeholder shown to users
#         dataloader
#             ...
```

### Fix

Apply the existing `@de_dsp.dedent` decorator (already used on the
`differential_expression` methods in the same files) to the affected methods:

| Model | Methods |
|-------|---------|
| `RNASeqMixin` (SCVI, LinearSCVI, …) | `get_normalized_expression`, `get_feature_correlation_matrix` |
| `TOTALVI` | `get_normalized_expression`, `get_protein_foreground_probability`, `get_feature_correlation_matrix` |
| `MULTIVI` | `get_normalized_expression`, `get_protein_foreground_probability` |
| `ContrastiveVI` | `get_normalized_expression` |
| `MRVI` | `get_normalized_expression` |
| `RESOLVI` | `get_normalized_expression`, `get_normalized_expression_importance` |

The change is documentation-only in effect: it adds the decorator (and the
`de_dsp` import where missing) so the placeholder is substituted. No runtim …

**@ori-kron-wis:** @jissen706 Thank you! That was missed indeed. merged (I will take care of the followup)

## #3783: fix: adding sysvi DE option and test.
**PR:** #3783 | **Last activity:** 2026-07-18T12:30:31Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-04-16 | **Labels:** autotune, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3783

also remove local_mode=True from updated ray version autotune tests.
close https://github.com/scverse/scvi-tools/issues/3782

**@ori-kron-wis:** also Jax updated version is not installed now. pinning it

## #3727: docs: add documentation for new differential abundance method
**PR:** #3727 | **Last activity:** 2026-07-12T13:00:59Z
**State:** merged | **Author:** @lordy5 | **Comments:** 2 | **Created:** 2026-02-24 | **Labels:** user guide, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3727

Added a page in the user guide to explain the new differential abundance method, similar to the existing page for differential expression.

**@ori-kron-wis:** @lordy5 Any updates on this one? Can it be merged?

**@lordy5:** @ori-kron-wis Hi Ori,
This is finished now and should be ready to merge.

## #3776: fix: AttributeError after rich upgrade and MultiVI errors after Mudata upgrade
**PR:** #3776 | **Last activity:** 2026-07-11T10:30:25Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-04-12 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3776

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3775
close https://github.com/scverse/scvi-tools/issues/3774
close https://github.com/scverse/scvi-tools/issues/3774

## #3741: docs: added docs for LLM agent integration with scvi-tools
**PR:** #3741 | **Last activity:** 2026-07-08T12:30:52Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-03-05 | **Labels:** macos tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3741

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3769

## #3798: feat: Add RESOLVI graph dataloader integration and benchmark CI
**PR:** #3798 | **Last activity:** 2026-07-07T14:09:52Z
**State:** open | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2026-05-05 | **Labels:** on-merge: backport to 1.5.x | **URL:** https://github.com/scverse/scvi-tools/pull/3798

**@canergen on `src/scvi/dataloaders/_graph_dataloader.py`:** You still use this construct.

## #3886: fix(resolvi): reduce peak memory during RESOLVI.load()
**PR:** #3886 | **Last activity:** 2026-06-28T10:56:38Z
**State:** closed | **Author:** @Qiaoli-Li-Res | **Comments:** 1 | **Created:** 2026-06-26 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3886

## Problem

Addresses  #3674

`RESOLVI.load()` consumed significantly more RAM than training, causing OOM on large datasets (e.g., 200k cells Xenium). Two sources of unnecessary memory allocation were identified:

## Root Causes & Fixes

### Fix 1: `setup_anndata()` re-ran `_prepare_data()` on every load

During `load()`, `setup_anndata()` is called with the original saved arguments (`prepare_data=True`). This re-ran `_prepare_data()` even when `index_neighbor` and `distance_neighbor` already existed in `adata.obsm`, causing:
- A full `adata.copy()` of all cells
- `sc.pp.neighbors()` recomputation on the full dataset

**Fix:** Skip `_prepare_data()` when neighbors are already valid (keys exist and indices are within bounds of the current adata).

### Fix 2: `on_load()` ran `train(max_steps=1)` unnecessarily

The generic `PyroBaseModuleClass.on_load()` runs `model.train(max_steps=1)` to initialize Pyro param shapes before restoring the saved param store. However, `RESOLVAE` uses a manually-written guide with statically known parameter names and shapes — `pyro.get_param_store().set_state()` is self-contained and does not require a prior forward pass.

**Fix:** Add a lightweight `on_load()` to `RESOLVAE` that directly restores the Pyro param store without a training step.

## Verification

Tested with synthetic data (20k cells × 2k genes):

| Version | tracemalloc peak |
|---|---:|
| Original | 0.109 GB |
| Patched | 0.036 GB |

- tracemalloc peak …

**@ori-kron-wis:** copy of https://github.com/scverse/scvi-tools/pull/3887

## #3763: fix(train): add flax to Jax import guard in _trainingplans
**PR:** #3763 | **Last activity:** 2026-06-26T14:00:39Z
**State:** closed | **Author:** @LiudengZhang | **Comments:** 1 | **Created:** 2026-03-25 | **Labels:** jax, on-merge: backport to 1.4.x, nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3763

# References and relevant issues

Closes #3762

## Description

When `jax` and `optax` are installed without `flax` (e.g., via `ott-jax`), `import scvi` fails because `_trainingplans.py` guards its Jax imports with only `jax + optax`, but the symbols it imports (`JaxBaseModuleClass`, `TrainStateWithState`) are defined in `_base_module.py` under a `jax + flax` guard.

This adds `flax` to the import guard in `_trainingplans.py` to match the upstream dependency, plus a regression test.

**@ori-kron-wis:** Added it without the additional test

## #3699: Add DRVI
**PR:** #3699 | **Last activity:** 2026-06-21T08:45:19Z
**State:** closed | **Author:** @moinfar | **Comments:** 3 | **Created:** 2026-02-04 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3699

Dear Maintainers,

Here, I have prepared [DRVI](https://github.com/theislab/drvi) for contribution as an external model, matching the latest version of scvi-tools.
In short, it contains:

- DRVI models with all the required PyTorch modules I wrote. Specifically,
  - FCLayers are modified to decode multiple parallel splits of the latent space at once. For this, we have a factory that generates hidden layers based on user setup.
  - The scArches Q2R mapping is implemented differently but shares some functionality.
  - The gene likelihood somehow registers parameters it needs to the model. So the wrappers are implemented separately.
- There are some additional functions to iterate over data and provide model outputs for interpretability, reconstruction, etc. Some of them seem redundant, but they have some details currently not available in RNASeqMixins.
- Interpretability functions to interpret additive decoders and plot latent space details and relevant genes.
- All the functions have tests to my knowledge.

I removed some extra stuff. The model may still contain much extra functionality. We can prune some after a discussion.
Please let me know if you need any further explanation of the code's functionality.

Thanks for your time.

**@moinfar on `src/scvi/data/fields/_arraylike_field.py`:** This is required so that we can have query to reference mapping beyond just batch_key (also for cols in cat_covs_key)

**@ori-kron-wis:** Hey @moinfar , can you update on the status of this?

**@moinfar:** Hi @ori-kron-wis

I don't know why this was automatically closed after I hard reset my main branch in the forked repo.
I made a new pull request #3866 with much more reuse of scvi code and removed as much extra functionality as possible (2k compared to 8k lines here). I added more info there.

## #3563: build: Adding support for python3.14
**PR:** #3563 | **Last activity:** 2026-06-20T14:30:20Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-10-20 | **Labels:** jax, autotune, hub, cuda tests, private tests, resolution tests, custom_dataloader, optional tests, internet tests, windows tests, macos tests, mps, on-merge: backport to 1.4.x, nonJAX, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3563

PR is ready but we will wait for other packages to be supportive (https://github.com/ray-project/ray/issues/56434)

## #3749: fix: PyTorch MRVI to match JAX implementation and work on GPU
**PR:** #3749 | **Last activity:** 2026-06-17T16:30:59Z
**State:** merged | **Author:** @justjhong | **Comments:** 8 | **Created:** 2026-03-16 | **Labels:** jax, on-merge: backport to 1.4.x, nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3749

Fixes the PyTorch MRVI implementation to be numerically equivalent to the JAX version and work correctly on GPU. With identical weights, all forward pass outputs and gradients now match between backends to within float32 precision (~1e-6).

Architecture fixes
- AttentionBlock: Rewrote to match Flax MultiHeadDotProductAttention — old version had extra projection layers and wrong output dimension (outerprod_dim * n_channels * n_heads vs correct
   outerprod_dim * n_channels)
- GELU: Changed to approximate='tanh' to match JAX's nn.gelu(approximate=True)
- LayerNorm epsilon: Set to 1e-6 to match Flax default (PyTorch defaults to 1e-5)
- EncoderUZ isomorphic case: Skip linear projection when n_latent == n_latent_u, matching JAX

DE bug fix
- Changed mapped_inference_fn to extract "eps" instead of "z" — using "z" caused z_base to be double-counted in the LFC computation path via compute_h_from_x_eps

GPU fixes
- pz_scale and n_obs_per_sample registered as buffers so they move to GPU with the model
- Tensor creation in compute_local_statistics and differential_expression now uses correct device
- Removed unnecessary @torch.inference_mode() from _get_inference_input/_get_generative_input
- Changed z_u_prior_scale default from mutable torch.zeros(1) to float

Minor fixes
- MLP default activation: nn.ReLU (class) → nn.functional.relu (function)
- label_index: added .to(torch.int64) cast, fixed shape from 1D to 2D
- inference(): replaced stringly-typed type(x).__nam …

**@justjhong:** @ori-kron-wis having trouble with codecov if you have suggestions or if it looks like somethings broken with the coverage computation

**@ori-kron-wis on `tests/external/test_mrvi_full_model_equivalence.py`:** The need for these tests is clear, but those tests are pretty long also, I would put the JAX flag on them (@pytest.mark.jax) so they will run only if mentioned (only once we make mrvi changes or a major jax version is released), as JAX is not mandatory anymore. then - need to add the jax label
I would also move them to a different folder (external/mrvi_jax or external/mrvi_torch) and perhaps change the structure to be equivalent to the rest of pytests files (we don't work with `if __name__ == "__main__":)`

**@ori-kron-wis:** > @ori-kron-wis having trouble with codecov if you have suggestions or if it looks like somethings broken with the coverage computation

Absolutely, something I had to fix sometime ago. It's about adding carry‑forward flags for codecov, because we have more labels now. Fix is already merged to main

**@ori-kron-wis on `tests/external/test_mrvi_full_model_equivalence.py`:** One more thing about this: the file Imports jax and jax.numpy at the top level without any guards. jax is not installed by default now, so it will cause an import error. potential fixes:
1. TYPE_CHECKING block
2.  pytest.importorskip("jax")
3. put the jax imports inside the test functions (+ adding those  @pytest.mark.jax decorators)

**@ori-kron-wis on `tests/external/test_mrvi_full_model_equivalence.py`:** easy to test it with non-jax label (its a scvi-tools installed for testing, but without jax) - the test suite should still work! (added)

**@ori-kron-wis (review, commented):** I validated the mrvi_tutorial we have and it's much closer to the original jax version. Looks great!

**@ori-kron-wis on `tests/external/test_mrvi_full_model_equivalence.py`:** This is my only remark

**@ori-kron-wis:** @justjhong can  we merge?

## #3833: implementing scpoli in scvi tools 🚧
**PR:** #3833 | **Last activity:** 2026-06-06T10:41:56Z
**State:** closed | **Author:** @ishitamjain | **Comments:** 1 | **Created:** 2026-06-06 | **URL:** https://github.com/scverse/scvi-tools/pull/3833

Integrating scpoli with the scvi tools, initial commit now will start tranining

**@ishitamjain:** Wrong repo

## #3722: feat: MLX SCVI addons
**PR:** #3722 | **Last activity:** 2026-05-27T10:01:19Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-22 | **Labels:** macos tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3722

## #3618: feat: add differential abundance for scvi-tools models
**PR:** #3618 | **Last activity:** 2026-05-24T14:00:20Z
**State:** merged | **Author:** @lordy5 | **Comments:** 4 | **Created:** 2025-11-24 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3618

@ori-kron-wis @canergen I've finished fixing some issues with the code and have now added tests. Let me know if there's anything else I should do.

**@ori-kron-wis (review, commented):** Thanks @lordy5, I have a few questions/clarifications, mainly engineering wise.
The general idea is to do as much code reuse, add more tests and have the support for the generalization of this function to all models in a proper way.

So far, we had the DA support for CytoVi and MrVI only.
1. Is this implementation here should be general enough for all models?
2. If this is the case, I would expect this PR to have more tests, for other models as well. I would at least add tests for SCANVI, TOTALVI (with mudata input) and a spatial model (RESOLVI, SCVIVA). This is something users are going to try out and lets make sure it works.
3. If theres no support for specific models I would add a warning of "DA is currently not supported" - This is something we did for get_normalized_expression …

**@canergen:** Some comments

> 1. Is this implementation here should be general enough for all models?
Yes, we should check with @florianingelfinger  for cytoVI though.
> 2. If this is the case, I would expect this PR to have more tests, for other models as well. I would at least add tests for SCANVI, TOTALVI (with mudata input) and a spatial model (RESOLVI, SCVIVA). This is something users are going to try out and lets make sure it works.
Sounds good. Let’s not blast up test time though.
> 3. If theres no support for specific models I would add a warning of "DA is currently not supported" - This is something we did for get_normalized_expression function.
It should be for all models except Stereoscope and CondSCVI/DestVI.
> 4. However, (3) was achieved because get_normalized_expression and for t …

**@lordy5:** Hi Ori and Can,
Thanks for the feedback and thoughts. I was also thinking about many of these things.

@ori-kron-wis
1) Yes however I haven't tested with other models yet as you said, and I guess we're not sure about cytovi yet.
2) Sounds, good, I will go ahead and add tests for other models. I was planning to, but wasn't sure which models it would be relevant for. I think I know which models to test with now after Can's feedback above.
3) Makes sense.
4) Yes, I definitely agree giving an error like (3) is a good way to handle unsupported models. However, I don't fully understand which way you're suggesting to do this. Is it that I should keep the base DA functionality in da_pytorch, and then make a wrapper in one of the mixins? Then for models that don't inherit from these mixins, …

**@florianingelfinger:** I think for CytoVI I would keep the DA as is (otherwise there may be some adaptation needed). I would also expose the aggregation function as for many cases the logsumexp favors high DA scores for outlier samples compared to sth like the logmedian.

## #3701: feat: Resolvi fix
**PR:** #3701 | **Last activity:** 2026-05-24T13:00:34Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-08 | **Labels:** windows tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3701

This is the addition added to ResolVI, following peer-reviews.

We can see the codes changes more clearly here.

## #3598: feat: Support for MLX in scvi model
**PR:** #3598 | **Last activity:** 2026-05-20T14:01:08Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-11-12 | **Labels:** macos tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3598

close https://github.com/scverse/scvi-tools/issues/3268

## #3697: fix: Revert the resolvi flag of IS
**PR:** #3697 | **Last activity:** 2026-05-11T11:31:41Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-02 | **Labels:** optional tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3697

## #3703: refactor: improve slow tests in scvi-tools and put all jax tests under new flag
**PR:** #3703 | **Last activity:** 2026-05-10T11:39:05Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 6 | **Created:** 2026-02-09 | **Labels:** jax, autotune, cuda tests, private tests, custom_dataloader, optional tests, internet tests, on-merge: backport to 1.4.x, nonJAX, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3703

**@ori-kron-wis on `src/scvi/external/cytovi/_plotting.py`:** @codex address that feedback

**@ori-kron-wis on `src/scvi/external/cytovi/_plotting.py`:** @codex address that feedback

**@ori-kron-wis on `src/scvi/external/cytovi/_plotting.py`:** @codex add code fix of your suggestions

**@ori-kron-wis on `src/scvi/external/cytovi/_plotting.py`:** @codex add code fix of your suggestions

**@ori-kron-wis on `src/scvi/external/cytovi/_plotting.py`:** @codex update the PR with the fix

**@ori-kron-wis on `src/scvi/external/cytovi/_plotting.py`:** @codex update the PR with the fix

## #3700: feat: Resolvi2
**PR:** #3700 | **Last activity:** 2026-05-09T13:00:07Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3700

to check what are the changes from main once we update the branch

## #3679: fix: Adding a flag of whether to run Importance Sampling in RESOLVI Differential Experssion
**PR:** #3679 | **Last activity:** 2026-05-02T17:30:05Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2026-01-19 | **Labels:** cuda tests, optional tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3679

**@canergen:** There is already a flag: weights. It's just the value is ignored. Otherwise, thanks for proposing the fix :).

**@ori-kron-wis:** > There is already a flag: weights. It's just that the value is ignored. Otherwise, thanks for proposing the fix :).

No No. weights, is still used and is doing a weighted choice of indexes at the very end.

It says it's supposed to not run IS if selected as "uniform", but IS will be run regardless. This is what you meant.

Up to you if to approve and merge this PR, or suggest a better fix, as I think the original intention was different from what is implemented in get_normalized_expression_importance right now.

In any case the flag of IS + num of samples / Monte Carlo steps should be open for user, as it can really take long time for them.

## #3694: Fix: Numpyro updates for dist.Normal that affects MrVI JAX
**PR:** #3694 | **Last activity:** 2026-05-02T15:00:20Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-01 | **Labels:** optional tests, on-merge: backport to 1.4.x, nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3694

Changed from dist.Normal(...).to_event(1) to MultivariateNormal with diagonal covariance because numpyro's MixtureSameFamily no longer accepts Independent distributions as components

## #3690: Feat: Add support for running scVI-Tools on TPU
**PR:** #3690 | **Last activity:** 2026-05-02T12:30:40Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-01-28 | **Labels:** cuda tests, on-merge: backport to 1.4.x, nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3690

close https://github.com/scverse/scvi-tools/issues/3688

## #3638: refactor: pandas3 support
**PR:** #3638 | **Last activity:** 2026-04-28T12:00:49Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2025-12-08 | **Labels:** autotune, cuda tests, private tests, custom_dataloader, optional tests, internet tests, on-merge: backport to 1.4.x, nonJAX, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3638

need to wait for anndata, mudata, scanpy updates

**@ori-kron-wis:** also mlflow is not yet supported with pandas3

**@ori-kron-wis:** We will have to remove all `pip install git+https://github.com/scverse/anndata appears` in the yaml of test once anndata is released as well as the changes in pyproject (will not need to pin anything)

## #3677: Tests: Added dispersion tests, including for scviva (+support)
**PR:** #3677 | **Last activity:** 2026-04-18T10:30:19Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-01-18 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3677

close https://github.com/scverse/scvi-tools/issues/3676

## #3666: feat: Introduce plan/trainer config objects with merge helpers. (#2904)
**PR:** #3666 | **Last activity:** 2026-04-15T14:33:33Z
**State:** merged | **Author:** @Sprengmeister-dev | **Comments:** 2 | **Created:** 2026-01-01 | **Labels:** autotune, hub, cuda tests, custom_dataloader, optional tests, internet tests, on-merge: backport to 1.4.x, nonJAX, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3666

## Summary
  This PR introduces explicit training configuration objects for scvi-tools, reducing reliance on loose kwargs and improving clarity across training APIs.

  ## Changes
  - Added `TrainingPlanConfig`, `TrainerConfig`, and related config dataclasses with a shared merge helper.
  - Wired `plan_config` / `trainer_config` through training mixins, TrainRunner, and model training wrappers.
  - Updated docs to document the new configuration pattern and added a user guide page.
  - Added unit tests for config merging behavior.

  ## Testing
  - `python -m pytest tests/train/test_trainingplans.py`
  - `python -m pytest tests/train/test_config.py`

  ## Notes
  - `plan_kwargs` and `**trainer_kwargs` remain supported; explicit configs are additive.

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/2904

**@ori-kron-wis:** Looks fine to me, thanks @Sprengmeister-dev

## #3660: fix: IG gets cont and categ covs in the reverse order
**PR:** #3660 | **Last activity:** 2026-03-31T09:00:28Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-12-31 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3660

## #3658: Fix: Resolvi module lognormal calculation
**PR:** #3658 | **Last activity:** 2026-03-28T14:00:34Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-12-28 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3658

## #3649: Fix bug in computing MRVI stratifications for adata other than self.adata
**PR:** #3649 | **Last activity:** 2026-03-18T14:04:31Z
**State:** merged | **Author:** @justjhong | **Comments:** 1 | **Created:** 2025-12-15 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3649

Addresses issue of running `get_local_sample_distances` on an anndata object other than self.adata. Implemented for both jax and pytorch versions.

**@ori-kron-wis (review, approved):** LGTM

## #3643: release: prepare files for release v1.4.1
**PR:** #3643 | **Last activity:** 2026-03-10T11:00:52Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-12-10 | **Labels:** autotune, cuda tests, private tests, resolution tests, custom_dataloader, optional tests, internet tests, macos tests, on-merge: backport to 1.4.x, nonJAX, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3643

## #3641: fix: issue with mrvi in lamin custom dataloader
**PR:** #3641 | **Last activity:** 2026-03-09T12:30:45Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-12-09 | **Labels:** custom_dataloader, optional tests, on-merge: backport to 1.4.x, nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3641

## #3628: Fix: loading a model with adata=None and adata not exists
**PR:** #3628 | **Last activity:** 2026-03-08T08:31:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2025-11-30 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3628

Have support to still load model with adata=None where adata not exists (like with adata False) and later use it in a new model

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3627

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3623

## #3615: fix: loading mechanism for new mrvi
**PR:** #3615 | **Last activity:** 2026-03-08T08:30:56Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-11-23 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3615

## #3622: fix: use the modality name and not hard coded "rna" or "atac" in multivi
**PR:** #3622 | **Last activity:** 2026-03-08T08:00:59Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-11-26 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3622

## #3632: build: support for ray 2.51+, igraph 1.0.0+
**PR:** #3632 | **Last activity:** 2026-03-08T07:30:11Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-12-07 | **Labels:** autotune, internet tests, windows tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3632

## #3713: feat: new features benchmark branch mlx assymetric annbatch
**PR:** #3713 | **Last activity:** 2026-02-26T09:46:04Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3713

## #3380: Feat: Update DestVI V2 model
**PR:** #3380 | **Last activity:** 2026-02-24T15:31:18Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-06-09 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3380

merge with main branch

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/1826

## #3616: feat: differential abundance for scvi-tools models
**PR:** #3616 | **Last activity:** 2026-02-22T20:05:42Z
**State:** closed | **Author:** @lordy5 | **Comments:** 2 | **Created:** 2025-11-24 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3616

still in progress

I still need to update comments, function headers, figure out return type for DA (dataframe didn't work when using sparse matrix for log probabilities), add testing

**@ori-kron-wis:** @lordy5 Please add only relevant files to this PR (right now all other code base files are deleted, I dont think you meant that) + tests + changlog + precommit fixes

**@lordy5:** > @lordy5 Please add only relevant files to this PR (right now all other code base files are deleted, I dont think you meant that) + tests + changlog + precommit fixes

Yes I didn't mean to do that I will fix it.

## #3717: feat: Added support for MutliGPU & covariates in JaxSCVI, and put MRVI default to Torch instread of JAX
**PR:** #3717 | **Last activity:** 2026-02-19T13:44:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2026-02-18 | **Labels:** jax, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3717

Also changed default mrvi to torch and added multgpu for JAXSCVI and dealt with Sparse0.18 breaking change for PPC

## #3601: fix: Added a fix to all models that fail using external indices w/o test indices
**PR:** #3601 | **Last activity:** 2026-02-17T19:30:05Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-11-17 | **Labels:** private tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3601

close https://github.com/scverse/scvi-tools/issues/3599

## #3609: docs: mrvi reference
**PR:** #3609 | **Last activity:** 2026-02-17T07:31:06Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-11-19 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3609

## #3606: docs: adding scvi-hub reference
**PR:** #3606 | **Last activity:** 2026-02-16T15:31:08Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-11-18 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3606

## #3596: docs: additional typos fix by AI for docstrings of functions
**PR:** #3596 | **Last activity:** 2026-02-10T13:00:55Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-11-12 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3596

## #3573: Feat: ML FLow integration
**PR:** #3573 | **Last activity:** 2026-02-09T12:30:44Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-10-23 | **Labels:** on-merge: backport to 1.4.x, mlflow | **URL:** https://github.com/scverse/scvi-tools/pull/3573

## #3580: feat: Add configurable mudata filename during autotune run
**PR:** #3580 | **Last activity:** 2026-02-09T12:00:47Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2025-11-02 | **Labels:** autotune, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3580

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3537#issuecomment-3470416638

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3537

## #3587: docs: Fixes to docs that were done using AI agent
**PR:** #3587 | **Last activity:** 2026-02-09T08:00:12Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-11-10 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3587

## #3570: Model: DiagVI
**PR:** #3570 | **Last activity:** 2026-01-28T08:00:32Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-10-21 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3570

**@ori-kron-wis:** closing here, a duplicate of https://github.com/scverse/scvi-tools/pull/3575

## #3564: release: Release 1.4.0.post1
**PR:** #3564 | **Last activity:** 2026-01-18T08:00:19Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-10-20 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3564

## #3558: test: removing jax from test-suite
**PR:** #3558 | **Last activity:** 2026-01-17T11:00:09Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-10-19 | **Labels:** on-merge: backport to 1.4.x, nonJAX | **URL:** https://github.com/scverse/scvi-tools/pull/3558

The idea here is to simulate the case where scvi-tools is being installed w/o jax, as it is starting 1.4.0, and then check all the tests, making sure everything works (beside the JAX-related tests)

## #3538: fix: UnboundLocalError for sliced_data in AnnTorchDataset.__getitem__
**PR:** #3538 | **Last activity:** 2026-01-15T12:25:49Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-09-21 | **Labels:** custom_dataloader, optional tests, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3538

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3535

## #3443: feat: Downstream Analysis functions multi GPU support
**PR:** #3443 | **Last activity:** 2026-01-15T12:25:08Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2025-07-27 | **Labels:** on-merge: backport to 1.3.x, multiGPU tests | **URL:** https://github.com/scverse/scvi-tools/pull/3443

Added general data loader kwargs to down stream analysis functions to be able to run a distributed sampler with them. Supported in scvi main models currently.

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3442

**@ori-kron-wis:** Should we also add to other models than the defaults?

## #3324: fix: mrvi - change self.adata to just adata inside the function compute local statistics
**PR:** #3324 | **Last activity:** 2026-01-15T12:23:55Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-05-14 | **Labels:** on-merge: backport to 1.3.x, optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3324

**@justjhong (review, approved):** Looks good thanks ori! Thanks for catching the other instances of the bug as well

## #3526: release: v1.4
**PR:** #3526 | **Last activity:** 2026-01-15T12:23:44Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-09-14 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3526

## #3264: fix: update IG for multimodal
**PR:** #3264 | **Last activity:** 2026-01-15T12:22:44Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-03-20 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3264

## #3418: Fix: DE
**PR:** #3418 | **Last activity:** 2026-01-15T12:22:31Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-07-10 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3418

## #3369: feat: added posterior predictive samples batch projection
**PR:** #3369 | **Last activity:** 2026-01-15T12:22:02Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 4 | **Created:** 2025-06-04 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3369

fix in LDA perplexity calc also

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3352

**@canergen on `src/scvi/model/_amortizedlda.py`:** Different PR? Feels wrong here but can be merged then.

**@ori-kron-wis on `src/scvi/model/_amortizedlda.py`:** I agree. let me separate this.

**@canergen (review, approved):** LGTM. Please create a separate PR for the ELBO fix.

## #3446: fix: need to have criticism module in init of scvi-tools
**PR:** #3446 | **Last activity:** 2026-01-15T12:21:37Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-07-31 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3446

close https://github.com/scverse/scvi-tools/issues/3445

## #3545: feat: Adding support for mudata in scib-metrics optimization
**PR:** #3545 | **Last activity:** 2026-01-13T10:30:49Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2025-09-28 | **Labels:** autotune, on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3545

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3537

**@ori-kron-wis:** Need to wait for this to be released first: https://github.com/YosefLab/scib-metrics/pull/234

## #3665: feat: Introduce plan/trainer config objects with merge helpers. (#2904)
**PR:** #3665 | **Last activity:** 2026-01-01T19:32:06Z
**State:** closed | **Author:** @Sprengmeister-dev | **Comments:** 0 | **Created:** 2026-01-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3665

## Summary
  This PR introduces explicit training configuration objects for scvi-tools, reducing reliance on loose kwargs and improving clarity across training APIs.

  ## Changes
  - Added `TrainingPlanConfig`, `TrainerConfig`, and related config dataclasses with a shared merge helper.
  - Wired `plan_config` / `trainer_config` through training mixins, TrainRunner, and model training wrappers.
  - Updated docs to document the new configuration pattern and added a user guide page.
  - Added unit tests for config merging behavior.

  ## Testing
  - `python -m pytest tests/train/test_trainingplans.py`
  - `python -m pytest tests/train/test_config.py`

  ## Notes
  - `plan_kwargs` and `**trainer_kwargs` remain supported; explicit configs are additive.

## #3664: feat: Introduce plan/trainer config objects with merge helpers. (#2904)
**PR:** #3664 | **Last activity:** 2026-01-01T19:15:07Z
**State:** closed | **Author:** @Sprengmeister-dev | **Comments:** 0 | **Created:** 2026-01-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3664

## Summary
  This PR introduces explicit training configuration objects for scvi-tools, reducing reliance on loose kwargs and improving clarity across training APIs.

  ## Changes
  - Added `TrainingPlanConfig`, `TrainerConfig`, and related config dataclasses with a shared merge helper.
  - Wired `plan_config` / `trainer_config` through training mixins, TrainRunner, and model training wrappers.
  - Updated docs to document the new configuration pattern and added a user guide page.
  - Added unit tests for config merging behavior.

  ## Testing
  - `python -m pytest tests/train/test_trainingplans.py`
  - `python -m pytest tests/train/test_config.py`

  ## Notes
  - `plan_kwargs` and `**trainer_kwargs` remain supported; explicit configs are additive.

## #3663: #2904 explicit configs
**PR:** #3663 | **Last activity:** 2026-01-01T19:09:17Z
**State:** closed | **Author:** @Sprengmeister-dev | **Comments:** 0 | **Created:** 2026-01-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3663

## Summary
  This PR introduces explicit training configuration objects for scvi-tools, reducing reliance on loose kwargs and improving clarity across training APIs.

  ## Changes
  - Added `TrainingPlanConfig`, `TrainerConfig`, and related config dataclasses with a shared merge helper.
  - Wired `plan_config` / `trainer_config` through training mixins, TrainRunner, and model training wrappers.
  - Updated docs to document the new configuration pattern and added a user guide page.
  - Updated tutorial notebooks to show `plan_config` usage.
  - Added unit tests for config merging behavior.

  ## Testing
  - `python -m pytest tests/train/test_trainingplans.py`
  - `python -m pytest tests/train/test_config.py`

  ## Notes
  - `plan_kwargs` and `**trainer_kwargs` remain supported; explicit configs are additive.
  - Notebooks updated in the `docs/tutorials/notebooks` submodule.

## #3662: feat: Introduce plan/trainer config objects with merge helpers. (#2904)
**PR:** #3662 | **Last activity:** 2026-01-01T19:04:34Z
**State:** closed | **Author:** @Sprengmeister-dev | **Comments:** 0 | **Created:** 2026-01-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3662

## Summary
  This PR introduces explicit training configuration objects for scvi-tools, reducing reliance on loose kwargs and improving clarity across training APIs.

  ## Changes
  - Added `TrainingPlanConfig`, `TrainerConfig`, and related config dataclasses with a shared merge helper.
  - Wired `plan_config` / `trainer_config` through training mixins, TrainRunner, and model training wrappers.
  - Updated docs to document the new configuration pattern and added a user guide page.
  - Updated tutorial notebooks to show `plan_config` usage.
  - Added unit tests for config merging behavior.

  ## Testing
  - `python -m pytest tests/train/test_trainingplans.py`
  - `python -m pytest tests/train/test_config.py`

  ## Notes
  - `plan_kwargs` and `**trainer_kwargs` remain supported; explicit configs are additive.
  - Notebooks updated in the `docs/tutorials/notebooks` submodule.

## #3524: feat: expose solver paramter to becnhmarker during autotune
**PR:** #3524 | **Last activity:** 2025-12-13T13:17:03Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-09-14 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3524

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3521

## #3494: feat: scviva scarches
**PR:** #3494 | **Last activity:** 2025-12-11T12:30:18Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-09-02 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3494

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3320

## #3482: chore(deps): add constraint to jax and jaxlib
**PR:** #3482 | **Last activity:** 2025-12-10T12:30:17Z
**State:** closed | **Author:** @TTTPOB | **Comments:** 1 | **Created:** 2025-08-22 | **Labels:** backlog | **URL:** https://github.com/scverse/scvi-tools/pull/3482

jax has announced deprecation of `from jaxlib.xla_extention import Device`. I've tested it still works in 0.6.0 but not in 0.6.2. `conda-forge` did not have a 0.6.1 package so I didn't test that.

Related url: https://github.com/jax-ml/jax/releases/tag/jax-v0.6.0

It said removal will happen in 0.7.0, but in my test, that was not the case.
<img width="1360" height="776" alt="image" src="https://github.com/user-attachments/assets/0720cb80-59b6-4cad-820f-b92aadd4cd15" />

It the future, maybe we can consider move to public stable api.

**@ori-kron-wis:** Closing as we put JAX optional dep now

## #3426: Refactor: Make Jax optional dependency
**PR:** #3426 | **Last activity:** 2025-12-10T12:00:28Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 8 | **Created:** 2025-07-20 | **Labels:** autotune, hub, cuda tests, private tests, custom_dataloader, on-merge: backport to 1.3.x, optional tests, internet tests, cuda optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3426

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/2281

**@ori-kron-wis:** Also close https://github.com/scverse/scvi-tools/issues/3179

Consider pinning it to 0.4.35 always - not recommended as many packages since upgraded

**@justjhong on `src/scvi/distributions/__init__.py`:** have you checked if you can use existing lazy loading libraries (eg lazy-loader) which can reduce the overhead of these init files?

**@justjhong on `src/scvi/distributions/_negative_binomial.py`:** same here it would be nice if you avoid putting all jax code into blocks as it removes git blame history as well. (of course if theres no better solution i agree this is a working solution)

**@justjhong on `src/scvi/external/mrvi_torch/_components.py`:** should this be in this PR?

**@justjhong (review, commented):** some high level comments, im sure you have considered this but is there any way to lazy load or is the way our code structured prohibit this?

side note: i think the git pr should be merging into the mrvitorch impl pr since the changes are showing up here.

**@ori-kron-wis on `src/scvi/distributions/__init__.py`:** I couldn't find a way around it so far, especially with JAX constraints now. I suggest continuing and have this in another PR, regardless of JAX.

**@ori-kron-wis on `src/scvi/distributions/_negative_binomial.py`:** The idea with all of those additions is to check jax and its dependencies are installed, as this PR is all about making it optional. Once we will remove JAX , we will remove those things as well, without the need to consider lazy-load as well

## #3516: Fix: Added missing model history in case of MultiGPU and able to log on step
**PR:** #3516 | **Last activity:** 2025-12-10T11:00:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-09-10 | **Labels:** autotune, hub, cuda tests, private tests, custom_dataloader, on-merge: backport to 1.3.x, optional tests, internet tests, cuda optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3516

Adding model history for global rank 0 only, in case of DDP, by using a temporary history file on master disk.
close https://github.com/scverse/scvi-tools/issues/3483

**@ori-kron-wis:** Also added the fix to be able to log within step.
close https://github.com/scverse/scvi-tools/issues/3020

## #3039: feat: MULTIVI Mudata Minification
**PR:** #3039 | **Last activity:** 2025-12-10T10:30:48Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 6 | **Created:** 2024-11-12 | **Labels:** multivi, on-merge: backport to 1.3.x, draft | **URL:** https://github.com/scverse/scvi-tools/pull/3039

multivi & totalvi minification on mudata

**@canergen on `src/scvi/model/_multivi.py`:** Why removed?

**@ori-kron-wis on `src/scvi/model/_multivi.py`:** didnt see it used anywhere, but got it back now.

**@canergen on `CHANGELOG.md`:** This should not be backported to the 1.2 branch and to any releases. It shouldn't be part of this commit.

**@ori-kron-wis on `CHANGELOG.md`:** will need to update the changlog

**@ori-kron-wis:** This branch is still waiting for logic fix for multivi

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/2257

## #3506: tests: change the tests to be on py3.13 by default
**PR:** #3506 | **Last activity:** 2025-12-09T10:01:05Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-09-09 | **Labels:** autotune, hub, cuda tests, private tests, custom_dataloader, on-merge: backport to 1.3.x, optional tests, internet tests, cuda optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3506

to see all new installations are working

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3453

## #3510: test: update test files with py313 pre stage
**PR:** #3510 | **Last activity:** 2025-12-08T19:00:34Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-09-09 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3510

as a first change - we change all yaml to run on py3.13 so we can test the built image of py 3.13 with the custom tests

## #3304: refactor: implement MrVI in PyTorch
**PR:** #3304 | **Last activity:** 2025-12-02T09:30:25Z
**State:** merged | **Author:** @lordy5 | **Comments:** 29 | **Created:** 2025-05-02 | **Labels:** custom_dataloader, on-merge: backport to 1.3.x, optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3304

Currently finished first rough implementation in torch, but need to make a lot of fixes and debug still.

**@ori-kron-wis:** In this (big) PR we also make the jax (and perhaps pyro) optional - that affects many models' dependency warning.
Added a duplication of old mrVI Jax version for reference/transition period until deprecated, if any (+its tests).
Added changelog, mrVi test will run from now on (needed to put their label)

**@ori-kron-wis:** close also https://github.com/scverse/scvi-tools/issues/2349

**@PierreBoyeau on `src/scvi/external/mrvi/_model.py`:** - typo in the warning.
- the same message should be present in the class docstring somehow.
- "This will be removed" -> "This class will still be usable, but will migrate to `external` models, and won't be as actively maintained as the PyTorch implementation." could make it clear where we stand with (Jax) MrVI

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_model.py`:** `TorchMRVI` could sound confusing if one simply wants to use MrVI and is not aware of our backend issues.
What I mean is that a regular user might be more naturally inclined to use `MRVI` than `TorchMRVI`.
An idea could be to rename:
- `MRVI` to `JaxMRVI`
- `TorchMRVI` to `MRVI`.

What do you think? If we go this route, a warning needs to be added to current `MRVI` to make clear the behavior of the model might not be exactly the same.

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_model.py`:** `MRVI` sounds more natural to use if one wants to use MrVI than `TorchMRVI`.

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_model.py`:** This applies to Jax modules, here, we should probably inherit from `BaseModelClass`

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_model.py`:** typo

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_module.py`:** There is a bug here. The original implementation in Jax initializes original sample embeddings from a Normal(0, 0.1^2)
Here, the current implementation adds noise to the embeddings, which does not align with the original implementation.

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_module.py`:** It seems like `_weight` could permit to initialize the sample fashion in the same fashion as in the Jax implementation

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_module.py`:** Alternatively, replace embedding with `nn.Parameter`, which makes initialization easier.

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_module.py`:** LGTM

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_components.py`:** comments can be cleaned

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_components.py`:** could remove comments

**@PierreBoyeau (review, changes requested):** The PR looks great. Please find a few comments, regarding minor/aesthetics details, except for a significant bug I found in one of the encoders. Before I dig any deeper in the code, now is a good time to check if TorchMRVI can reproduce the sample stratifications in monocytes

**@ori-kron-wis on `src/scvi/external/mrvi_torch/_model.py`:** Its a good question and we actually had this way before, but decided to change back to the current situation just for users backcompatibility between versions (i.e MRVI is still JAX and they will be able to load their previous models naturally, scripts will run and so on). Hopefully those warnings will be enough for this transition period.

**@ori-kron-wis on `src/scvi/external/mrvi_torch/_module.py`:** Seems to me to just remove this code block, as init.normal_(self.embedding.weight, std=0.1) exists after init of the embedding, like in jax, and like in other encoders/decoder. This is the only encoder the noise is added afterwards as well.

**@PierreBoyeau on `src/scvi/external/mrvi_torch/_module.py`:** Sounds good!

**@justjhong on `src/scvi/dataloaders/_custom_dataloders.py`:** dataloaders is spelled incorrectly in filename

**@justjhong on `src/scvi/dataloaders/_custom_dataloders.py`:** looks like a job for a separate pr but why is this function being hardcoded? It seems really bad for maintenance

**@justjhong on `src/scvi/external/mrvi_torch/_components.py`:** remove if unused

**@justjhong on `src/scvi/external/mrvi_torch/_components.py`:** why do you need this?

**@justjhong on `src/scvi/external/mrvi_torch/_components.py`:** why do you need to explicitly call train here and below?

**@justjhong on `src/scvi/external/mrvi_torch/_components.py`:** add comment of dimensions for kv as well

**@justjhong on `src/scvi/external/mrvi_torch/_components.py`:** would be helpful to move over the docstrings from the old components file where applicable

**@justjhong (review, commented):** amazing work! this is a huge task so thanks for doing it so carefully. I just left a few comments for readability and style but as far as I could tell the code looks equivalent to the jax implementation

**@ori-kron-wis on `src/scvi/external/mrvi_torch/_model.py`:** we decided to move on with a backend parameter ("jax" or "torch") to the MRVI class

**@ori-kron-wis on `src/scvi/dataloaders/_custom_dataloders.py`:** yes, we use hard-coded registry to support the custom dataloaders. I agree we need to reconsider in a later PR (not only for mRVI but more generally)

**@ori-kron-wis on `src/scvi/external/mrvi_torch/_components.py`:** just a legacy from the jax implementation, i suppose. we still need this wrapper to pass the activation

**@ori-kron-wis on `src/scvi/external/mrvi_torch/_components.py`:** no need i suppose

## #3495: update CytoVI docstrings/ fix RTD rendering issues
**PR:** #3495 | **Last activity:** 2025-12-02T06:30:19Z
**State:** merged | **Author:** @florianingelfinger | **Comments:** 0 | **Created:** 2025-09-02 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3495

Parameters blocks:
	•	Removed type hints and trailing colons
	•	Kept defaults in prose (e.g., “Default: 20”).
	•	Used backticks for keys/paths (e.g., adata.obs['batch'], X_CytoVI).

Returns sections:
	•	Uniform prose format.
	•	Clarified shapes/behaviors where helpful; no API changes.

Warns/Raises/Notes/Examples:
	•	Standardized headings and wording.

Minor cleanups:
	•	Fixed a couple of param-name mentions in text to match actual arguments.
	•	Terminology changes.

## #3492: docs: more docs updates v2
**PR:** #3492 | **Last activity:** 2025-12-01T12:30:23Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-09-02 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3492

## #3488: docs: more docs links update
**PR:** #3488 | **Last activity:** 2025-11-30T18:00:30Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-09-01 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3488

## #3486: docs: Updated models internal links
**PR:** #3486 | **Last activity:** 2025-11-30T12:30:09Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-09-01 | **Labels:** Still Needs Manual Backport, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3486

updated docs links for models, removed setup_anndata for multivi for v1.4

## #3378: Feat: Updated DestVI model
**PR:** #3378 | **Last activity:** 2025-11-19T12:51:25Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-06-08 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3378

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/1826

## #3603: Update contributing guide link in README.md
**PR:** #3603 | **Last activity:** 2025-11-18T07:22:19Z
**State:** merged | **Author:** @agdenadel | **Comments:** 1 | **Created:** 2025-11-18 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3603

**@ori-kron-wis:** @agdenadel Thank you for this!

## #3478: test: additional tests for scviva DE
**PR:** #3478 | **Last activity:** 2025-11-18T06:30:08Z
**State:** merged | **Author:** @LevyNat | **Comments:** 0 | **Created:** 2025-08-19 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3478

## #3477: feat: Fix scarches surgery in SysVI
**PR:** #3477 | **Last activity:** 2025-11-17T15:00:18Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-08-19 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3477

## #3466: Fix scarches surgery in SysVI
**PR:** #3466 | **Last activity:** 2025-11-17T14:00:42Z
**State:** merged | **Author:** @Hrovatin | **Comments:** 9 | **Created:** 2025-08-15 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3466

Changes to scarches implementation from @ori-kron-wis in https://github.com/scverse/scvi-tools/pull/3448
Not yet tested on real data.

**@ori-kron-wis:** @Hrovatin made small fixes (pre-commit issue) + I had the transfrom_batch as a parameter in archesmixin, as we generally don't use globals in a model (except for classes names) and more models might benefit from this perhaps.
But perhaps youll want to emphasis this in the tutorial now.

beside that looks good. also tutorial. is there anything else missing? or we good to merge?

**@Hrovatin:** @ori-kron-wis  The purpose of the class attribute for preventing batch surgery in SysVI is that we want to disable surgery on batch whenever SysVI is used, as discussed [here](https://github.com/scverse/scvi-tools/pull/3448#discussion_r2264607523) with @canergen.
Changing it to a method parameter defeats its purpose. I would strongly push for having it as a class param as this is the only way I could find to message the user that model can not be used with batch surgery (raise error automatically). But if you have another suggestion on how to achieve this feel free to adjust.

EDIT: I guess another option would be to add a validator hook to that scarches function that I can override in SysVI if that fits better

**@Hrovatin on `src/scvi/model/base/_archesmixin.py`:** Should be turned back to class attribute. This is nothing that the user should choose - the purpose is to automatically raise an error

**@ori-kron-wis:** > @ori-kron-wis The purpose of the class attribute for preventing batch surgery in SysVI is that we want to disable surgery on batch whenever SysVI is used, as discussed [here](https://github.com/scverse/scvi-tools/pull/3448#discussion_r2264607523) with @canergen. Changing it to a method parameter defeats its purpose. I would strongly push for having it as a class param as this is the only way I could find to message the user that model can not be used with batch surgery (raise error automatically). But if you have another suggestion on how to achieve this feel free to adjust.
>
> EDIT: I guess another option would be to add a validator hook to that scarches function that I can override in SysVI if that fits better

The reason is clear to me. Lets think of a solution that involves the …

**@Hrovatin:** @ori-kron-wis, do you have a suggestion on how to achieve it? All my ideas (above) require modification of scarches mixin

**@ori-kron-wis:** yes I just added load_query_data wrapper to sysvi with forcing transfer_batch=False. thats it.

**@Hrovatin:** @ori-kron-wis I fixed it a bit to ensure it is used properly and extended a test to test for it.

**@ori-kron-wis:** please fix the pre-commit errors so we can merge this

**@Hrovatin:** @ori-kron-wis done

## #3474: docs: change location of mrvi,tahoe100,custom_dl new tutorials
**PR:** #3474 | **Last activity:** 2025-11-17T12:00:28Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-08-19 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3474

## #3473: Fix: update several models' differential_accessibility issues
**PR:** #3473 | **Last activity:** 2025-11-17T12:00:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-08-19 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3473

close https://github.com/scverse/scvi-tools/issues/3472

## #3441: build: Dropping the support of python 3.10 in scvi-tools v1.4
**PR:** #3441 | **Last activity:** 2025-11-16T12:30:30Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-07-24 | **Labels:** autotune, cuda tests, private tests, custom_dataloader, on-merge: backport to 1.3.x, optional tests, internet tests, cuda optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3441

## #3456: feat: CytoVI
**PR:** #3456 | **Last activity:** 2025-11-16T09:00:35Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 8 | **Created:** 2025-08-04 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3456

**@canergen on `src/scvi/external/cytovi/_utils.py`:** I don’t like this. Let’s make it a bigger discussion whether we want NN functions in the code base.

**@canergen (review, changes requested):** Remove read/write functions from here and plotting code. Happy to discuss PyNNDescent use but then it should first be in base model and then we can add missing pieces here. Not convinced yet though. The mask layer in transformations is a bad idea, why not use code similar to totalVI here or at least a sparse matrix with 0 and 1.

**@ori-kron-wis on `src/scvi/external/cytovi/_utils.py`:** @florianingelfinger I think we missed it here, didnt we say pynndescent should be mandatory now?

**@ori-kron-wis:** > Remove read/write functions from here and plotting code. Happy to discuss PyNNDescent use but then it should first be in base model and then we can add missing pieces here. Not convinced yet though. The mask layer in transformations is a bad idea, why not use code similar to totalVI here or at least a sparse matrix with 0 and 1.

Plotting functions should be specific for CytoVI , and applied in the tutorial (to come) as an example of how to do analysis with CytoVI. Obviously, we dont care for plotting in scvi-tools, but then the other option will be to implement them inside the tutorial. But if they will be heavily use, we could think to keep them in the code base.

**@canergen:** Currently, we mainly have those as _utils.py in the reproducibility repos and expect people to use those. It adds a lot of code to maintain and good plotting functions require quite some additional things. We also created a separate utils repo in the past: destvi_utils which broke. Maintaining it as tightly as scVI-tools adds a lot of burden.

**@ori-kron-wis:** ok. @florianingelfinger we can refer the tutorial to use those functions from the cytovi reproducible repo (need to obviously make it public) and then remove them from scvi-tools code base here.

Of course, like in the case of destvi and totalvi, those reproducibility repos codes tend to break with time as no-one manages them and knows how to fix them, so we need to carefully think this.

**@florianingelfinger on `src/scvi/external/cytovi/_utils.py`:** It has anyway been a tutorial dependency and we said that we can keep it as an optional dependencies in case the users wanna utilize the NN functionalities.

**@florianingelfinger:** We can move the read/write and plotting discussion offline. I think they are crucial to facilitate low entry hurdles for cytometry users for which there are much less established options available compared to other modalities.

## #3448: feat: adding scarches/classifier support in sysvi
**PR:** #3448 | **Last activity:** 2025-11-16T08:30:27Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 30 | **Created:** 2025-07-31 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3448

**@ori-kron-wis:** Currently not available.
@Hrovatin, there is a demand for it. Do you want to contribute?

**@Hrovatin:** Hi @ori-kron-wis
If people are using the model and there is general demand I would be up for adding scarches.

With classifier do you mean the classier loss from scanvi or classification for cell type transfer?

However, someone would need to help with testing it as I only have access to a Mac (so someone running it on Linux would be need to make sure GPU support works as expected).

I assume I could just follow [src/scvi/model/_scvi.py](https://github.com/scverse/scvi-tools/blob/9e88eb162940fa2b63eb1c7478598d5e22c1df82/src/scvi/model/_scvi.py#L23) for scarches right?

**@ori-kron-wis:** @Hrovatin
Yes I think you can follow the implementation of scarches as with other models and the idea I was thinking of is mimicking the use of the classifier as with scanvi, but have its loss incorporated into the overall sysvi model "regular" loss.
Then, we could have it as a SysANVI model? or as an extension to the current one?

@canergen What are your thoughts?

You will have our support with full test suite checks, no worries.

**@canergen:** ScArches is very straightforward and just requires importing the correct class. There was request for sysANVI. @Hrovatin I would likely not built it, if you built it, it likely requires computing classification loss of both input as well as cyclic input classification loss, it could otherwise create weird behavior.

**@Hrovatin:** Yes, I would not feel comfortable adding the classification loss without being able to run benchmarks.

But I see the value of adding a tutorial on how to do (KNN) classification on top of any scvi-tools model (e.g. similar as someone suggested [here](https://discourse.scverse.org/t/conduct-scanvi-after-running-sysvi-on-multi-platform-data/3745/2)) - is this something you may be able to add on your side?

**@canergen:** https://docs.scvi-tools.org/en/1.3.3/tutorials/notebooks/hub/query_hlca_knn.html and the suggestion was me 👍

**@Hrovatin:** Ok then I will work on adding scarches and simply link that tutorial (or relevant place in it) at the end of the SysVI tutorial to show how it can be done.

**@ori-kron-wis:** I already put the scarches, you will just need to validate from your end.

**@Hrovatin:** Thank you @ori-kron-wis , will start testing it and adding to the tutorial now over the weekend.

**@Hrovatin on `tests/external/sysvi/test_sysvi.py`:** Why are only the first 10 genes compared? - If the test is to assure that the prepare query anndata works, I would also shuffle columns in the mock data before, as now they are both created equal anyways.

**@Hrovatin on `tests/external/sysvi/test_sysvi.py`:** I think this needs adding additional categories to properly test scarches

**@Hrovatin on `tests/external/sysvi/test_sysvi.py`:** The `pesudoinput_data_indices` param could be skipped here. In general, I should have made better tests than just the runthroughs.

**@Hrovatin (review, changes requested):** There are some changes I need to make to tests

**@canergen on `tests/external/sysvi/test_sysvi.py`:** What does it mean to redefine pseudoinput for the Arches model. It should still be the old pseudoinputs after training. Is this done properly right now?

**@canergen on `tests/external/sysvi/test_sysvi.py`:** The pseudoinput should also be frozen during query mapping, except the user requests to unfreeze them.

**@Hrovatin on `tests/external/sysvi/test_sysvi.py`:** What should be frozen are parameters in the VampPrior - as these inputs are used to initialise them. E.g. https://github.com/scverse/scvi-tools/blob/19f8bd5b2552a9bd94eb11041ae5221705299705/src/scvi/external/sysvi/_priors.py#L115
So we would need to add logic that if using in scarches mode they stay frozen. Need to inspect a bit more how the current scarches implementation wokrs to get this right.

**@Hrovatin on `tests/external/sysvi/test_sysvi.py`:** @canergen I assume we want to enable surgery both on batch and the other categorical covariates right? Since then I need to make sure this is properly handled in the cycle.

**@canergen on `tests/external/sysvi/test_sysvi.py`:** While originally we only supported batch, both are now supported. I think especially for the setup in sysVI, where batch is the system and covariate is the actual sample (right?), not allowing Arches for system would be fine IMO but we need to have covariates working.

**@canergen on `tests/external/sysvi/test_sysvi.py`:** By default they are supposed to be frozen (if shape stays the same it’s frozen for Arches). However, I’m afraid here that if pseudoinput for query has a different shape than reference it will train it. So likely we need to check it and throw an error if setting pseudoinput during query mapping.

**@canergen on `tests/external/sysvi/test_sysvi.py`:** Sorry for not being more helpful with actually checking things (I’m on my phone), while Ori is working again tomorrow and likely can help with getting it working. ;)

**@Hrovatin on `tests/external/sysvi/test_sysvi.py`:** ok then I will firs enable it on covariates (and keep system/batch fixed) - as I think that enabling it on system would require extra benchmarking on data, which I currently can not do

**@Hrovatin on `tests/external/sysvi/test_sysvi.py`:** no worries and thanks for the info - I will go through scarches code to confirm how it would affect sysvi

**@ori-kron-wis on `tests/external/sysvi/test_sysvi.py`:** @Hrovatin Feel free to suggest a fix and merge it into this PR

**@Hrovatin on `tests/external/sysvi/test_sysvi.py`:** @ori-kron-wis is it possible that the test you added for scarches setup may be wrong? Because I am looking at [scarches tutorial](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/multimodal/scarches_scvi_tools.html) and it suggests that the new model should be made directly with the load method (copied below) - which should then automatically take care of the created parameters.
```
scvi_query = scvi.model.SCVI.load_query_data(
    pancreas_query,
    scvi_ref,
)
```

**@Hrovatin on `tests/external/sysvi/test_sysvi.py`:** @ori-kron-wis since we want to disable scarches if number of batches (here systems) is different (allowing only surgery on covariates), we would need to adapt either prepare or load data method - should I create a new scarches child class that adapts one of the two methods accordingly?

**@ori-kron-wis on `tests/external/sysvi/test_sysvi.py`:** I havent tested anything, just added the mixin into your model and made a default test, which might be expended.
Feel free to change anything that seems right for you (you're the owner of this model)

**@ori-kron-wis on `tests/external/sysvi/test_sysvi.py`:** Better to save code, can it be part of the current implementation with some flag or internal check?
If its too complex and no other choice then you should inherit it / implement the relevant function as part of your model.

**@Hrovatin on `tests/external/sysvi/test_sysvi.py`:** @ori-kron-wis for some reason I can not close comment threads - is this some kind of scvi-tools repo setting?

**@Hrovatin:** @ori-kron-wis  please have a look at https://github.com/scverse/scvi-tools/pull/3466

**@Hrovatin:** @ori-kron-wis @canergen I also updated the tutorial https://github.com/scverse/scvi-tutorials/pull/468

## #3243: feat: fast SHAP approximation
**PR:** #3243 | **Last activity:** 2025-11-16T08:30:26Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-03-10 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3243

updates in shap

**@ori-kron-wis:** putting this on hold for now.

## #3451: test: Put the slowest unit tests under tags
**PR:** #3451 | **Last activity:** 2025-11-02T12:00:21Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-08-03 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3451

## #3452: fix: library_size in totalvi, summary_stats duplicate fields and checkpointing with autotune
**PR:** #3452 | **Last activity:** 2025-11-02T12:00:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-08-03 | **Labels:** autotune, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3452

fix in library size in totalvi, added a check for existing fields in summary_stats and added checkpointing for autotune
close https://github.com/scverse/scvi-tools/issues/1906
close https://github.com/scverse/scvi-tools/issues/1744
close https://github.com/scverse/scvi-tools/issues/2580

**@ori-kron-wis:** also updated the installation page and the cuda workstations yaml files (to support jax changes)

## #3572: Fix installation command quotes in installation.md
**PR:** #3572 | **Last activity:** 2025-10-30T07:36:40Z
**State:** closed | **Author:** @alexandre-jf-fernandes | **Comments:** 2 | **Created:** 2025-10-22 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3572

Updated installation commands to use single quotes for package names.

**@ori-kron-wis:** Hey @alexandre-jf-fernandes ,
While this is true for mac OS, in Linux (the most popular platform to run scvi-tools), you can run those commands without the quotations. In what OS did you try to run?

In any case, I agree we can add a comment for other platforms (but we don't want to give the whole pip install constraints - its not related to scvi-tools)

**@ori-kron-wis:** will be part of https://github.com/scverse/scvi-tools/pull/3579

## #3439: fix: update the colab test , to be version agnostic
**PR:** #3439 | **Last activity:** 2025-10-21T15:30:35Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-07-23 | **Labels:** on-merge: backport to 1.3.x, internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3439

## #3430: fix: add SupervisedModuleClass to the classifier
**PR:** #3430 | **Last activity:** 2025-10-21T13:00:11Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-07-22 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3430

also add test for save and load SOLO model, and updated the docs

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3429

## #3417: Fix: remove a bad legacy code in archesmixin
**PR:** #3417 | **Last activity:** 2025-10-21T12:30:43Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-07-10 | **Labels:** custom_dataloader, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3417

Also added a scarches test for resolvi

## #3454: [wip] hierarchical scanvi
**PR:** #3454 | **Last activity:** 2025-10-15T12:46:40Z
**State:** closed | **Author:** @PierreBoyeau | **Comments:** 0 | **Created:** 2025-08-04 | **Labels:** on-merge: backport to 1.4.x | **URL:** https://github.com/scverse/scvi-tools/pull/3454

## #3424: build: Added matplotlib as a dep for scVIVA
**PR:** #3424 | **Last activity:** 2025-10-14T10:00:09Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-07-16 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3424

## #3362: feat: adding annCollection dataloader
**PR:** #3362 | **Last activity:** 2025-10-04T15:30:09Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 6 | **Created:** 2025-05-29 | **Labels:** Still Needs Manual Backport, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3362

based on https://github.com/scverse/scvi-tools/issues/3018

**@canergen on `docs/user_guide/use_case/custom_dataloaders.md`:** In addition to those we also added a {class}`scvi.dataloaders.CollectionAdapter` dataloader which is an scvi-tools wrapper for AnnData's AnnCollection.
This API is intended for training models on a set of AnnData files. AnnCollection creates a layy concatenation of disk-backed files. The dataloader jointly subsets these datasets along the observations axis.
This wrapper mimics the standard API, soo in practice, users wrap their collection objects then proceed with the scvi-tools workflow as normal and not using the custom dataloader workflow.
Note that in order to use it count data should be in sparse form (sparse.csr_matrix).

**@canergen on `src/scvi/dataloaders/_anncollection.py`:** Do we need those functions. In case, it might get called we should improve the error message but likely we can just remove it.

**@canergen on `src/scvi/dataloaders/_anncollection.py`:** Improve error message. Would this fail? I could see calling it on a subset of the data and it shouldn't fail then?

**@canergen on `src/scvi/dataloaders/_anncollection.py`:** Fails if the collection contains less than 64 cells?

**@ori-kron-wis on `src/scvi/dataloaders/_anncollection.py`:** just a legacy from the implementation that we took it from. lets remove.

**@canergen:** There seems to be more legacy. Can your remove all and tag me? I can have another look then.

## #3401: tests: added colab test function
**PR:** #3401 | **Last activity:** 2025-10-04T13:30:10Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-06-26 | **Labels:** on-merge: backport to 1.3.x, internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3401

**@ori-kron-wis:** selenium web tests

## #3409: docs: user guide docs links
**PR:** #3409 | **Last activity:** 2025-10-04T13:00:08Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-07-06 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3409

## #3407: docs: user guide docs links
**PR:** #3407 | **Last activity:** 2025-10-04T11:30:06Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-07-06 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3407

## #3405: docs: totalanvi docs links
**PR:** #3405 | **Last activity:** 2025-10-04T08:30:11Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-07-03 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3405

## #3379: fix: scVIVA test names, minify functions
**PR:** #3379 | **Last activity:** 2025-09-20T11:00:10Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-06-08 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3379

fix testing names, minify in scviva

## #3385: release: scvi-tools 1.3.2
**PR:** #3385 | **Last activity:** 2025-09-20T10:30:09Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-06-22 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3385

## #3384: fix: raise error on no model in autotune
**PR:** #3384 | **Last activity:** 2025-09-20T10:30:07Z
**State:** merged | **Author:** @emmanuel-ferdman | **Comments:** 0 | **Created:** 2025-06-11 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3384

## PR Summary
This small PR simply raises an exception on no model in `test_run_autotune_scvi_with_scib` test case.

## #3349: Revert "feat: nicheVI release"
**PR:** #3349 | **Last activity:** 2025-09-11T10:15:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3349

Reverts scverse/scvi-tools#3172

## #3512: This PR builds on #3501 and adds unit test for optimizer and scheduler states
**PR:** #3512 | **Last activity:** 2025-09-10T06:39:57Z
**State:** closed | **Author:** @alehuerta1 | **Comments:** 2 | **Created:** 2025-09-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3512

**@alehuerta1:** @ori-kron-wis it wouldn't let me push to your fork, so I created a branch on my own fork and added the requested unit test.

**@ori-kron-wis:** thank you, @alehuerta1, I'll take it from here.

## #3381: docs: update colab link
**PR:** #3381 | **Last activity:** 2025-09-09T13:00:16Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-06-09 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3381

## #3247: feat: added python 3.13 support
**PR:** #3247 | **Last activity:** 2025-09-03T12:00:24Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 3 | **Created:** 2025-03-12 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3247

**@ori-kron-wis:** waiting for ray autotune to support py3.13 (this is also why RTD is failing)

**@Zethson:** https://github.com/ray-project/ray/blob/master/pyproject.toml#L2

are they not?

**@ori-kron-wis:** > https://github.com/ray-project/ray/blob/master/pyproject.toml#L2
>
> are they not?

Yep. Thanks for noticing!

## #3373: fix: Perplexity calculation in Amortized LDA
**PR:** #3373 | **Last activity:** 2025-09-03T10:00:12Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-06-05 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3373

## #3350: feat: Nathan niche vi
**PR:** #3350 | **Last activity:** 2025-09-01T11:30:53Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-22 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3350

## #3363: docs: add references in docs to new preprocessing tutorial
**PR:** #3363 | **Last activity:** 2025-09-01T11:30:33Z
**State:** merged | **Author:** @lordy5 | **Comments:** 0 | **Created:** 2025-05-29 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3363

## #3360: fix: change None column to "None" in IG single modality
**PR:** #3360 | **Last activity:** 2025-08-27T06:30:18Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-29 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3360

close https://github.com/scverse/scvi-tools/issues/3359

## #3355: fix: totalanvi_scaraches fix
**PR:** #3355 | **Last activity:** 2025-08-25T07:00:13Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-25 | **Labels:** Still Needs Manual Backport, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3355

totalavi sc arches fix, totalanvi tests fix, RTD changes, C.dataloder from scanvi from scvi fix.

## #3172: feat: nicheVI release
**PR:** #3172 | **Last activity:** 2025-08-20T16:30:28Z
**State:** merged | **Author:** @LevyNat | **Comments:** 35 | **Created:** 2025-02-03 | **Labels:** Still Needs Manual Backport, on-merge: backport to 1.3.x, draft | **URL:** https://github.com/scverse/scvi-tools/pull/3172

**@ori-kron-wis on `src/scvi/external/nichevi/_base_module.py`:** please move this class into the _module.py file.
We cant have 2 base_module files in the codebase, very confusing.

**@ori-kron-wis on `src/scvi/external/nichevi/_base_module.py`:** you meant "NicheLossOutput" (its the same as original now), please make sure

**@ori-kron-wis on `src/scvi/external/nichevi/_components.py`:** can the z.ndim be different than 2 or 3? in such case what will be the value of qkv?

**@ori-kron-wis on `src/scvi/external/nichevi/_base_module.py`:** seems to me those next lines can be simply re-written in a for loop of different attributes, all is going under same thing (but I guess we need to fix also original class)

**@ori-kron-wis on `src/scvi/external/__init__.py`:** a tutorial and model description doc are missing

**@ori-kron-wis on `src/scvi/external/nichevi/_module.py`:** see the warning of this function: "The `one_hot` function is deprecated in v1.2 and will be removed in v1.3. "
"Please use the `one_hot` function in PyTorch instead."
please use nn.functional.one_hot and verify

**@ori-kron-wis on `src/scvi/external/nichevi/_base_module.py`:** please go over docstrigs again, seems some things are missing , e.g "niche_loss"

**@ori-kron-wis on `src/scvi/external/nichevi/_base_module.py`:** I understand you were mimicing what happens in original base_module LossOutput, but here I suggest 2 options in order for better understanding:
- make the nichVI LossOutput inherit the original base module LossOutput and add the very small changes or composition_loss and niche_loss during init
- other option: create a regular __init__ function for this class and use just what is needed

**@ori-kron-wis on `src/scvi/external/nichevi/_module.py`:** remove comments of what is not relevant

**@ori-kron-wis on `src/scvi/external/__init__.py`:** There is a convention that we start a class name with Capital letter

**@ori-kron-wis on `src/scvi/external/nichevi/_model.py`:** minification had some changes lately, did you follow up with all updates? is there something different with nichevi minification or inheriting from BaseMinifiedModeModelClass is enough?
for example get_minified_adata_scrna has a different sign now

**@ori-kron-wis on `src/scvi/external/nichevi/_model.py`:** to make sure minificaiton is working create a test of it

**@ori-kron-wis on `tests/external/nichevi/test_nichevi.py`:** add a minification test, if indeed relevant to nichevi: do a minified model and check if several downstream analysis function produce the same results as the pre-minified model (see similar tests for reference)

**@ori-kron-wis on `src/scvi/external/nichevi/_vaemixin.py`:** once again this file name is not good as it is the same as base vaemixin for the general purpose. but you will probably remove it.

**@ori-kron-wis on `src/scvi/external/nichevi/_vaemixin.py`:** I think that making a mixin from those 2 functions is not relevant and they can already be part of the nichVI model.
This is unless you are certain more models will use this mixin? even then, I wouldn't start from creating a mixin from 2 functions, it is just too specific for nicheVI right now.

**@ori-kron-wis on `src/scvi/external/nichevi/_rnamixin.py`:** Once again, please remove this file and have this single function directly as part of the nicheVI model (see other models as reference), Rename (Remove) this file

**@ori-kron-wis on `src/scvi/external/nichevi/differential_expression/__init__.py`:** remvoe comment that are not relevant

**@ori-kron-wis on `src/scvi/external/nichevi/differential_expression/_classifier.py`:** give a better more specific name for this file

**@ori-kron-wis on `src/scvi/external/nichevi/differential_expression/_dataclass.py`:** give better name for file

**@ori-kron-wis on `src/scvi/external/nichevi/differential_expression/_de_utils.py`:** what is under comment please remove. we do not merge such things to main

**@ori-kron-wis on `src/scvi/external/nichevi/differential_expression/_de_core.py`:** this is also already exists for the main use of DE. why do we need to have this duplications?
Can't it be inherited from updated DE , init and adjusted locally with those parameters? will save alot of code.

**@ori-kron-wis on `tests/external/nichevi/test_nichevi.py`:** except for the fact that it is actually running, dont you also want to verify the pytest to give us good results?

**@ori-kron-wis on `tests/external/nichevi/test_nichevi.py`:** I would add to check if model is trained and several down stream analysis function you should use

**@ori-kron-wis:** please also add changelog record, links to tutorials and model descriptions (see other models that were merged recently like resolvi, sysvi)

**@LevyNat on `src/scvi/external/nichevi/differential_expression/_de_core.py`:** Too many changes due to the neighbor computations, renamed it to _niche_de_core

**@LevyNat on `src/scvi/external/__init__.py`:** as soon as I finish running experiments, because you can't load models if you changed the class

**@LevyNat on `src/scvi/external/nichevi/_rnamixin.py`:** so I remove  NicheRNASeqMixin and NicheVAEMixin, I copy the fcts and instead inherit from RNASeqMixin and VAEMixin

**@LevyNat on `tests/external/nichevi/test_nichevi.py`:** model._check_if_trained(warn=False) ?

**@LevyNat on `tests/external/nichevi/test_nichevi.py`:** e.g. I take tests/model/test_models_with_minified_data.py, rewrite prep_model, then test_scvi_with_minified_adata_save_then_load, test_scvi_with_minified_adata_get_latent_representation

**@canergen on `docs/user_guide/models/nichevi.md`:** Typo nicheVI.

**@canergen on `docs/user_guide/models/nichevi.md`:** Not scRNAseq. All technologies are not sequencing based.

**@canergen on `docs/user_guide/models/nichevi.md`:** Introduce T beforehand as the number of cell-types.

**@canergen on `src/scvi/external/__init__.py`:** At least first letter large for classes. Just call the class NICHEVI - will be more user friendly.

**@canergen on `src/scvi/external/__init__.py`:** Duplicate.

**@canergen on `src/scvi/external/__init__.py`:** You need to release a reproducibility repo with the version of code that you used and use this for revision. See resolVI archive in my GitHub.

## #3346: docs: update docs with correct tutorial refs
**PR:** #3346 | **Last activity:** 2025-08-20T15:01:03Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-22 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3346

## #3343: ci: make the tests of macos & windows work
**PR:** #3343 | **Last activity:** 2025-08-20T12:30:14Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-21 | **Labels:** on-merge: backport to 1.3.x, internet tests, windows tests, macos tests | **URL:** https://github.com/scverse/scvi-tools/pull/3343

macos: by changing the jax version
windows: not installing custom dataloaders packages by default

## #3231: Update Decipher docs
**PR:** #3231 | **Last activity:** 2025-08-19T09:02:30Z
**State:** merged | **Author:** @justjhong | **Comments:** 6 | **Created:** 2025-03-03 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3231

This PR:
- Updates reference to latest bioRxiv version.
- Adds a reference to the Trajectory class to include it in doc compilation.

**@justjhong:** @ori-kron-wis @canergen how do you suggest i include the Trajectory class in order to get it into the API docs?

**@ori-kron-wis:** hi @justjhong I think you mean to add it to the developer.md and update the relevant init files where it is saved.

also note I updated several things that were missing from the docs

**@justjhong:** Thank you @ori-kron-wis! this is exactly what I was looking for. Also, thanks for putting the placeholder for the user guide. Will try to get this filled out soon.

**@ori-kron-wis:** @justjhong can we merge this for now?

**@justjhong:** @ori-kron-wis yes its good to merge

**@ori-kron-wis:** Hey @justjhong , do you think https://docs.scvi-tools.org/en/stable/user_guide/models/decipher.html will be filled anytime? I think it can make users more engaged with this model, and it left empty since merging....

## #3331: fix: update bug of installation with custom dataloder
**PR:** #3331 | **Last activity:** 2025-08-18T08:35:55Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-15 | **Labels:** custom_dataloader, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3331

## #3307: fix: Gracefull Jupyter shutdown addon
**PR:** #3307 | **Last activity:** 2025-08-18T08:33:37Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-05-08 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3307

adding the remark suggested in [https://github.com/Lightning-AI/pytorc…h-lightning/issues/20317](https://github.com/Lightning-AI/pytorch-lightning/issues/20317)

**@canergen:** Ugly but the functionality is important.

## #3237: feat: supervised module class to be used with semisupervised models.
**PR:** #3237 | **Last activity:** 2025-08-18T08:32:24Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 5 | **Created:** 2025-03-04 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3237

**@canergen on `docs/user_guide/models/resolvi.md`:** Why?

**@canergen (review, approved):** Make sure scANVI fix tutorial yields the same results. Quite sensitive to bugs.

**@ori-kron-wis on `docs/user_guide/models/resolvi.md`:** :-) , it cant link to the tutorial otherwise

**@ori-kron-wis:** we validated this by comparing the before & after tutorials results of methylanvi and scanvi
@ethanweinberger FYI

**@ethanweinberger:** > we validated this by comparing the before & after tutorials results of methylanvi and scanvi @ethanweinberger FYI

Perfect. Thank you for pushing this forward :)!

## #3164: feat: SemiSupervised Training Mixin class
**PR:** #3164 | **Last activity:** 2025-08-18T08:32:13Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 6 | **Created:** 2025-01-27 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3164

use what @ethanweinberger  already made as a basis to semisupervisedtrainingmixin
We would like to add more functionality to it (e.g: interoperability)

**@canergen on `src/scvi/model/base/_training_mixin.py`:** have you tried it? does it take forever?

**@ori-kron-wis on `src/scvi/model/base/_training_mixin.py`:** I guess I need to also check for large dataset (well have this in a tutorial).
IG works fast , shap is dependent on the number of classes

**@canergen on `src/scvi/model/base/_training_mixin.py`:** Yes shap is known to be slow. I'm not sure we need it. IG is fine. Is this function argument exposed?

**@canergen on `src/scvi/model/base/_training_mixin.py`:** Can we link to https://www.nature.com/articles/s41592-024-02511-3 for why this is useful and validation of this approach?

**@canergen (review, approved):** I'm not sure that we need shap. If it works, we can keep it. Add citation of https://www.nature.com/articles/s41592-024-02511-3.

**@ori-kron-wis on `src/scvi/model/base/_training_mixin.py`:** yes

## #3067: fix: CUDA Minified Tests following refactoring
**PR:** #3067 | **Last activity:** 2025-08-18T08:31:46Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-04 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3067

Update test_models_with_minified_data.py with to cpu()

## #3238: feat: get_norm function property
**PR:** #3238 | **Last activity:** 2025-08-18T08:30:21Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-03-05 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3238

added get_norm property and check for all models + also the criticism guide

## #2939: In 1.1.5 autotune change in RunConfig parameter from local_dir to storage_path
**PR:** #2939 | **Last activity:** 2025-08-18T08:28:43Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 3 | **Created:** 2024-08-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2939

close https://github.com/scverse/scvi-tools/issues/2908

This patch fix is intended to be released as 1.1.6 to meet users request

**@canergen on `docs/release_notes/index.md`:** Remote the not part of 1.2.x please. CHANGELOG is a chronological document and shouldn't refer forward.

**@canergen on `docs/release_notes/index.md`:** Please add a reference to the issue so it becomes clear why we did it.

**@canergen:** Have you removed the file changes?

## #3277: feat: extra_payload_autotune flag
**PR:** #3277 | **Last activity:** 2025-08-18T08:28:16Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-03-26 | **Labels:** autotune, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3277

added the extra_payload_autotune flag for the vae, scanvae modules so that only when scib autotune happend it will use it

## #3226: feat: check for early stopping with validaiton size==0
**PR:** #3226 | **Last activity:** 2025-08-18T08:26:05Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-03-02 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3226

## #3294: feat: Linear SCVI adata minifiction
**PR:** #3294 | **Last activity:** 2025-08-18T08:25:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2025-04-23 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3294

added adata minification for linear scvi

**@canergen on `src/scvi/model/_linear_scvi.py`:** maybe ldvae_latent_qzm? Not critical though.

**@ori-kron-wis on `src/scvi/model/_linear_scvi.py`:** correct

## #3255: fix: sysVI get normalzied expression fix
**PR:** #3255 | **Last activity:** 2025-08-18T08:24:22Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-03-17 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3255

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3251

## #3259: feat: TotalANVI model updated
**PR:** #3259 | **Last activity:** 2025-08-18T08:23:13Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-03-18 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3259

**@ori-kron-wis:** Also added the scib-metrics optimization support for this model in this branch

## #3159: fix: nan failure during training
**PR:** #3159 | **Last activity:** 2025-08-18T08:22:27Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 10 | **Created:** 2025-01-21 | **Labels:** Still Needs Manual Backport | **URL:** https://github.com/scverse/scvi-tools/pull/3159

Using SaveCheckpoint callback with on_exception can save the best optimal model up to the point it crashed due to Nan's in loss or gradients.
See an example (using Michal's data):

```
import scvi
from scvi.train._callbacks import SaveCheckpoint
from scvi.model import SCANVI
import pandas as pd
import numpy as np
import scanpy as sc
import torch
torch.set_float32_matmul_precision('high')

pd.set_option('display.max_rows', 50)
pd.set_option('display.max_columns', 50)
pd.set_option('display.width', 1000)
scvi.settings.seed = 0

early_stopping_kwargs = {
    'early_stopping': True,
    'early_stopping_monitor': 'elbo_validation', #'train_loss'
    'early_stopping_patience': 50,
    'early_stopping_mode': "min",
    'early_stopping_min_delta': 0.0,
    #'check_val_every_n_epoch': 1,
    #'check_finite': True,
}

ScviM = scvi.model.SCVI.load("/home/access/scvi_forScanVI4")

lvae = scvi.model.SCANVI.from_scvi_model(
                ScviM,
                unlabeled_category='unlabeled',
                labels_key="celltypes_steven2",
                linear_classifier=True,
            )
lvae.train(batch_size=1024,n_samples_per_label=100, max_epochs=500, gradient_clip_val=0,
           **early_stopping_kwargs , detect_anomaly=False, enable_checkpointing=True,
           callbacks=[SaveCheckpoint(monitor="elbo_validation", load_best_on_end=True)]) #breaks at epoch 58

#WE now want to laod this model and continue to train it
model = SCANVI.load( …

**@canergen on `src/scvi/train/_callbacks.py`:** what's this \033[31m string?

**@canergen on `src/scvi/train/_callbacks.py`:** what's this comment here?

**@canergen on `src/scvi/train/_callbacks.py`:** can we refine the printing here instead of two prints statements.

**@canergen on `src/scvi/train/_trainer.py`:** does it do anything?

**@canergen on `tests/train/test_callbacks.py`:** does this give a NaN?

**@ori-kron-wis on `src/scvi/train/_callbacks.py`:** it prints the reason in red to screen

**@ori-kron-wis on `src/scvi/train/_callbacks.py`:** you tell me :-). it came from resolvi merge

**@ori-kron-wis on `src/scvi/train/_callbacks.py`:** we can do it in one line of course.

**@ori-kron-wis on `src/scvi/train/_trainer.py`:** its working, but does it help in avoiding gradients nan exception? in my test case, no.
it just changed the epoch it failed. Basically, its a common practice to use it when such a thing happens.

But, we can still use it via the trainer kwargs and not explicitly with the train function signature. Ill revert.

See velovi model, its part of it.

**@ori-kron-wis on `tests/train/test_callbacks.py`:** of course not. its a placeholder for now.
I was hoping that we could come up with a unit test data that causes the on exception to work in a pytest env. If we do we can use it here and check we get what we expect.

## #3262: feat: early stopping with kl warm up wait steps
**PR:** #3262 | **Last activity:** 2025-08-18T08:21:59Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-03-19 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3262

## #2936: feat(train) Add support for categorial covariates in scArches
**PR:** #2936 | **Last activity:** 2025-08-18T08:21:12Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2024-08-12 | **Labels:** P1 | **URL:** https://github.com/scverse/scvi-tools/pull/2936

closes https://github.com/scverse/scvi-tools/issues/2583

**@canergen:** Can you please run https://docs.scvi-tools.org/en/1.0.2/tutorials/notebooks/scarches_scvi_tools.html with adding categorical covariate key in addition to the batch key and by replacing batch_key with categorical covariate key and verify that the results are the same?

**@ori-kron-wis:** Results were the same

## #3313: ci: Ori 1.3.x resolvi fixes backport
**PR:** #3313 | **Last activity:** 2025-08-18T08:20:48Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-13 | **URL:** https://github.com/scverse/scvi-tools/pull/3313

## #2868: style: add initial tensor shape typing to vae
**PR:** #2868 | **Last activity:** 2025-08-18T08:20:05Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-06-28 | **URL:** https://github.com/scverse/scvi-tools/pull/2868

closes #2541.

draft implementation of adding jaxtyping tensor shape annotation to vae

**@martinkim0:** Pros:
- Same syntax across JAX, PyTorch, and NumPy (not sure about Xarray or Sparse yet)
- Track shape annotations for tensors, which can make it easier to catch bugs earlier

Cons:
- Can be tedious to add typing to every function - probably need to decide when it's recommended and when it's optional
- Can sometimes lead to more verbose code

Other considerations:
- Need to use the same axis names across all the models for consistency, so need a good system to sync these and manage axis name conflicts

## #3336: docs: add missing descriptions and tags to new tutorials
**PR:** #3336 | **Last activity:** 2025-08-18T06:30:06Z
**State:** merged | **Author:** @lordy5 | **Comments:** 0 | **Created:** 2025-05-18 | **Labels:** tutorials, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3336

Descriptions and tags were missing on the tutorial cards for some of the newer tutorials (on the new tutorials index page), and I added them.

## #3333: docs: update docs use cases with correct installations
**PR:** #3333 | **Last activity:** 2025-08-13T13:30:16Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-15 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3333

## #3328: ci: Ensure that compatible bionty version is installed
**PR:** #3328 | **Last activity:** 2025-08-13T08:00:25Z
**State:** merged | **Author:** @Zethson | **Comments:** 1 | **Created:** 2025-05-14 | **Labels:** custom_dataloader, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3328

Might not make a difference in most or even all cases but this is how you're supposed to install lamindb and the correct bionty version.

**@ori-kron-wis:** @Zethson Thanks. Added

## #3276: tutorial index page with filterable list
**PR:** #3276 | **Last activity:** 2025-08-13T07:30:22Z
**State:** merged | **Author:** @lordy5 | **Comments:** 0 | **Created:** 2025-03-26 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3276

# Custom sphinx directives for filterable lists
Created custom sphinx directives which can be used to create a filterable list of cards, and used these directives to create a filterable list of tutorial cards for the tutorials index page.

These directives could also be used to create similar filterable lists easily if needed in other parts of the documentation.

## customcard
The first custom directive is `customcard` which is used to create, in this case, a card displaying information about a single scvi-tools tutorial. It has `path` parameter for specifying the path in the documentation to the tutorial, and a `tags` parameter for the tags describing that tutorial, which will be used for filtering in the list. The description for the tutorial goes in the directive's content.

This directive automatically generates the title, description, and group name that will be displayed on the card, as long as the correct path has been provided. The `customcard` directive should be placed a model group's index file (such as index_scrna.md).

Example:
```
\```{customcard}
:path: notebooks/scrna/harmonization
:tags: Analysis, Integration, Transfer-learning, Dimensionality-reduction, Removal-of-variance

This is a test description. Put the description as the main content of the customcard directive.
\```
```
## customlist
The second custom directive is `customlist` which creates a filterable list from all of the customcard directives. During the documentation build pro …

## #3230: Tutorials page alternative
**PR:** #3230 | **Last activity:** 2025-08-12T19:00:13Z
**State:** closed | **Author:** @lordy5 | **Comments:** 0 | **Created:** 2025-03-03 | **Labels:** tutorials, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3230

In this PR I created an alternative option for the tutorials index page. I think it is better than the previous option and has the following differences:

1. Broke up longer tutorial groups, like scRNA-seq into smaller subgroups, each with its own dropdown.
2. Used MyST cards instead of a list-table for each tutorial link. I think this looks less cluttered.
3. Used markdown headers so that users can easily navigate to the model type they want using the right sidebar.
4. Reordered tutorials and subgroups in a more logical way so that the page reads more like a tutorial.
5. Added descriptions for each subgroup so users have a better idea of whether those tutorials are relevant to them.

I think something like this layout is about as simplified as I can get with built in MyST while still allowing the user to skip to particular sections using the right sidebar. From the different options I've already tried, I think if there is an additional layer of subgroupings/labels/dropdowns then the page becomes too cluttered and is less helpful.

Still open for suggested changes and improvements of course.

![Screenshot 2025-03-03 at 8 07 07 PM](https://github.com/user-attachments/assets/6240212c-4b10-42bd-93f1-7f0991d238b3)

## #3326: fix: Remove collection.load() from MappedCollectionDataModule
**PR:** #3326 | **Last activity:** 2025-08-12T18:30:49Z
**State:** merged | **Author:** @Koncopd | **Comments:** 1 | **Created:** 2025-05-14 | **Labels:** custom_dataloader, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3326

`collection.load()` loads all `AnnData` objects into memory, this is very problematic for large datasets.

**@ori-kron-wis:** Thanks @Koncopd for noticing it!

## #3325: Update pyproject.toml
**PR:** #3325 | **Last activity:** 2025-08-12T12:00:21Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3325

## #3317: docs: update docs use cases index
**PR:** #3317 | **Last activity:** 2025-08-11T14:02:11Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-13 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3317

Update index_use_cases.md

## #2932: feat(dataloaders): Custom dataloader registry support
**PR:** #2932 | **Last activity:** 2025-08-11T13:30:50Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 69 | **Created:** 2024-08-07 | **Labels:** custom_dataloader, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/2932

**@canergen on `.github/workflows/test_linux.yml`:** what's this?

**@canergen on `src/scvi/model/_scanvi.py`:** We should include the case that CAT_COVS_KEY is in registry.

**@canergen on `src/scvi/model/_scanvi.py`:** Can you create a seperate PR and merge it that changes the if statement to use_observed_lib_size=False (see vae code).

**@canergen on `src/scvi/model/_scanvi.py`:** Is it supported to have both adata and registry?

**@canergen on `src/scvi/model/_scvi.py`:** Wouldn't this also work if adata exists?

**@canergen on `src/scvi/model/_scvi.py`:** I don't think we need the if statement.

**@canergen on `src/scvi/model/_scvi.py`:** See above, change this check. For customdataloader we should assert that it's not computing library_log_means and vars this is not supported. Currently it would give an error if use_observed_lib_size=False

**@canergen on `src/scvi/model/_scvi.py`:** This should be in base or somewhere else. It doesn't make sense in scVI.

**@canergen on `src/scvi/model/_scvi.py`:** This needs to be defined for each model. Can we reduce the amount of duplicate code by adding something similar to setup_anndata?

**@canergen on `src/scvi/model/_scvi.py`:** It should be pytorch.DataLoader right? Martin has done typing for it in the current code.

**@canergen on `src/scvi/model/_scvi.py`:** Not following?

**@canergen on `src/scvi/model/base/_archesmixin.py`:** We need to verify for dataloaders that the gene names are matching.

**@canergen on `src/scvi/model/base/_archesmixin.py`:** And the order.

**@canergen on `src/scvi/model/base/_archesmixin.py`:** This check and the ones below are independent of datamodule or AnnData, right? Remove the indent.

**@canergen on `src/scvi/model/base/_archesmixin.py`:** I am not sure why every code here is displayed as modified?

**@canergen on `src/scvi/model/base/_archesmixin.py`:** Does this work with a dataloader?

**@canergen on `src/scvi/model/base/_archesmixin.py`:** Why do we need adata here?

**@canergen on `src/scvi/model/base/_base_model.py`:** I'm not following this one. What is the exception with GIMVI?

**@canergen on `src/scvi/model/base/_base_model.py`:** what's this?

**@canergen on `src/scvi/model/base/_base_model.py`:** where do we need transfer_fields? can we make it work with datamodule?

**@canergen on `src/scvi/model/base/_base_model.py`:** do we need two get_var_names function?

**@canergen on `src/scvi/model/base/_base_model.py`:** should be validated also for a dataloader.

**@canergen on `src/scvi/model/base/_base_model.py`:** Does this work with dataloader. Documentation should be updated then.

**@canergen on `src/scvi/model/base/_save_load.py`:** Is adata false here? Do we need a default value for registry?

**@canergen on `src/scvi/model/base/_training_mixin.py`:** We should take here n_obs from summary stats to make it compatible with a dataloader.

**@canergen on `src/scvi/model/base/_training_mixin.py`:** See below we don't need the if statement.

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** Remove this block, we don't need it.

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** no need to.

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** not getting it.

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** test this with a second model trained using dataloader

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** I like this part. It's nice.

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** does batch size have an effect. I thought it's defined by the datamodule?

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** just download 10 cells - see below with obs_value_filter.

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** I assume we need to make it.

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** We should have more tests that actually fail - using different genes without prepare_query_anndata and different batch categories. Assert that it fails.

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** checking that an AnnData model can be trained using datamodule. Do we really want it?

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** uses AnnData for inference?

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** check here that using different genes and different batches fails. You can take much fewer cells here, like 1000.

**@canergen on `tests/dataloaders/test_custom_dataloader.py`:** What's this?

**@canergen on `tests/model/test_scvi.py`:** Does model._make_data_loader exist for all models? We should then add the test to the other models as well?

**@canergen on `tests/model/test_scvi.py`:** Is the dataloader sufficient to also setup the model and does setup_datamodule work for it?

**@ori-kron-wis on `tests/dataloaders/test_custom_dataloader.py`:** yes it is redundant

**@ori-kron-wis on `src/scvi/model/_scvi.py`:** I guess you mean using data fields. Let's remember this once everything works.

**@canergen on `src/scvi/dataloaders/_custom_dataloders.py`:** does this create a requirement for lamindb? Can we make MappedCollectionDataModule a lazy load?

**@canergen on `src/scvi/dataloaders/_custom_dataloders.py`:** expose "unlabeled"?

**@canergen on `src/scvi/model/_scanvi.py`:** print warning.

**@canergen on `src/scvi/model/_scvi.py`:** remove module_init_on_train. This is deprecated code with the new dataloader implementation.

**@canergen on `src/scvi/model/_scvi.py`:** does this work for AnnData? Can we remove the if statement here?

**@canergen on `src/scvi/model/base/_base_model.py`:** Remove if adata statement in 791.

**@canergen on `src/scvi/model/base/_training_mixin.py`:** Should be fixed.

**@ori-kron-wis on `src/scvi/model/base/_archesmixin.py`:** beucase of "if adata:" in line 108 all is indented.

**@marianogabitto:** Hi Ori,
      I gave it a try to this branch. First, I needed to install psutil. Second, when I ran the tutorial, I found an error:

Code:

model = scvi.model.SCVI(adata=None, registry=datamodule.registry, datamodule=datamodule)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/allen/programs/celltypes/workgroups/rnaseqanalysis/Mariano/Anaconda3/envs/scvi-env-largedata/lib/python3.12/site-packages/scvi/model/_scvi.py", line 184, in __init__
    self.module = self._module_cls(
                  ^^^^^^^^^^^^^^^^^
TypeError: VAE.__init__() got an unexpected keyword argument 'datamodule'

**@marianogabitto:** I fixed it.

In the tutorial file: scvi-tools/docs/user_guide/use_case /custom_dataloaders.md

Replace the line:
model = scvi.model.SCVI(adata=None, registry=datamodule.registry, datamodule=datamodule)

with:
model = scvi.model.SCVI(adata=None, registry=datamodule.registry)

**@ori-kron-wis:** @marianogabitto thanks. I fixed those things.
Also see the test_custom_dataloder.py file and the corresponding tutorial on this to know the full capabilities we have currently on c.dataloders (https://github.com/scverse/scvi-tutorials/pull/425).

As you also saw, my concern right now is the slowness of the process, in the data loading between batches. Let's focus on this.
Did you find/ have any suggestions on how we could make it faster?

feel free to fork the branch and add your commits.

**@marianogabitto:** Hi Ori,
        I am adding the point that I brought in discourse: I compared head to head the TileDB and the regular anndata loaders and Tile is 50% slower. I tested the TileDB dataloader ir regular and DDP mode and what is causing the delay is the slow access to data. GPU peaks and process super fast but in between batches there is a long waiting time

Let me tell you how I did this comparison. On the one hand, I save the TileDB experiment as an anndata and I run scvi regularly. On the other hand, I grab the data loader code from scvi (splitting, Anndataloader, AnnDataset) and create an scvi external AnnData loader (just to be sure there was no difference between running the anndata in regular scvi versus passing it as a new anndataloader).

2 questions:
        1) If you can wait …

**@canergen:** Just checking is it still faster if you load the AmnData in disk backed mode? This would indeed be surprising while the other overhead could come from loading from disk? Any chance to use a fast SSD storage of the data as usually recommended for from-disk loading. Data could also be scattered across SSDs and there tileDB might have suggestions how to optimize this - not perfect randomness is not really an issue if they first randomize order on disks (not a single experiment on one SSD).

**@marianogabitto:** Speeds are:
anndata in memory > anndata backed >~ tileDB .

yes, I am testing two things: I am talking with my support team about a partition with fast disk access and touching base with tiled about how to optimize this.

**@ori-kron-wis:** @marianogabitto I will try to do some testing on my end.
Actually, the whole part of "on_before_batch_transfer" was something that I inherited from the census implementation long ago, but I never had the time to check it fully (see https://github.com/chanzuckerberg/cellxgene-census/blob/756708e9aa18791b7bae3712e9dd66d2b6ce9d75/api/python/notebooks/experimental/pytorch_scvi.ipynb)
and it makes sense to me, it might be the bottleneck.
We are not in a rush to release it. we can wait for the inputs from support team.

**@marianogabitto:** But you need the "on_before_batch" to move the batch to PyTorch, no ? isn't the reason of that callback to get the X, batch, labels data and to move it to tensors? what happens if they are already tensors?

**@marianogabitto:** One more... how about making the anndata_manager and the registry tutorial ?

**@ori-kron-wis:** We will deal with everything, but let's take it step by step. on_before_batch is needed of course, but lets see how we can improve it.

**@ori-kron-wis:** Your suggestion worked and I do see much better performance in train time when using
```
datamodule.setup()
model = scvi.model.SCVI(
    adata=None,
    registry=datamodule.registry,
    n_layers=n_layers,
    n_latent=n_latent,
    gene_likelihood="nb",
    encode_covariates=False,
)
# creating the dataloader for trainset
training_dataloader = (
    datamodule.on_before_batch_transfer(batch, None)
    for batch in datamodule.train_dataloader()
)
import time
start = time.time()
model.train(
    datamodule=training_dataloader,
    #datamodule=datamodule,
    max_epochs=100,
    batch_size=1024,
    # accelerator="gpu",
    # devices=-1,
    # strategy="ddp_find_unused_parameters_true",
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```
S …

**@marianogabitto:** Ori, I got lost ... what branch should I look for the tutorial? What branch should I check for testing your commits?

**@ori-kron-wis:** This are the tutorials:
https://app.reviewnb.com/scverse/scvi-tutorials/pull/425/

tests are in the current branch

**@marianogabitto:** Ori, this is not working for me. When I invoke in the notebook:
training_dataloader = (
    datamodule.on_before_batch_transfer(batch, None) for batch in datamodule.train_dataloader()
)
I get:
switching torch multiprocessing start method from "fork" to "spawn"
and then errors out....

**@marianogabitto:** Ori, all the examples that I am listing below are run by removing the code ".on_before_batch_transfer()". The way I posted before.

1) When num_workers=0, I can train with low speeds, defined as below. When I fix number of workers, like num_workers=4,12 or 24. The trainer takes forever to initialize and then is even slower than below.


2) Can you monitor your GPU usage with nvitop or nvtop? Let me tell you my head-to-head comparisons.

- TIleDB from cell census. I believe that this is reading from S3, so it is never actually copy data to disk.
It takes 120 sec/it to train. I see GPU activity almost zero all the time except at moments when it picks to 100%.

- TIleDB from anndata created from the query . This is reading from a local disk directory.
It takes 11 sec/it to train. …

**@ori-kron-wis:** Hi @marianogabitto ,
Thanks

1. I made several changes, and I added the on_before_batch_transform into the class, it is not part of the analysis code now. So if you pulled the branch and reinstalled, you will get errors for running the same code as before.
I have updated the tutorials (see there), sorry for this.

But im not following on your code, can you share what you are running exactly so we can compare?

2. Regarding the GPU behavior. I see it the same.
The data you use matters (the speed enhancement is seen in larger data, not smaller ones).

I dont think GPU is not utilized, it just that the data load is much slower in tiledb, as you said 100 times slower in that sense. so while with adata the data loading is 1s we see almost continuous use of the GPU and in the tileDB s …

**@marianogabitto:** Ori,
     I am testing updates in 12 hours. Sorry for the delay.
     One more thing in the meantime. It will be great to expose the scvi Anndata DataLoader as an example of what is going on internally. This code does not work because the BatchDistributedSampler is not outputting the samples with the correct dimensions (In DDP), but if you help me solve it, it will be great.

## Code ##
from scvi.dataloaders import DataSplitter

scvi.model.SCVI.setup_anndata(adata, batch_key="batch", categorical_covariate_keys=['cell_type', 'donor'])
ad_manager = scvi.model.SCVI._get_most_recent_anndata_manager(adata, required=True)

model = scvi.model.SCVI(
            registry=ad_manager._registry,
            gene_likelihood="nb",
            encode_covariates=False,
        )

ad_manag …

**@ori-kron-wis:** Hi @marianogabitto ,
Your code above should work in multiGPU settings, just add `distributed_sampler=True` to the DataSplitter call

Besides that I made several other updates for this PR, census/lamin custom dataloaders should be working now for scvi/scnavi/scarches/load/save/multiGPU/covariates integration

## #3309: ci: remove Jax version constraint
**PR:** #3309 | **Last activity:** 2025-08-11T11:30:29Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-12 | **Labels:** on-merge: backport to 1.3.x, optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3309

Removing the jax constraint and adding a warning for version in mrVI training, as jax <=0.4.35 is not supported by newer versions of CUDA which becomes more popular and default

## #3308: Fixes resolVI.
**PR:** #3308 | **Last activity:** 2025-08-06T13:30:07Z
**State:** merged | **Author:** @canergen | **Comments:** 1 | **Created:** 2025-05-08 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3308

Several bug fixes for reported issues.

https://github.com/scverse/scvi-tools/issues/3283
https://github.com/scverse/scvi-tools/issues/3208
https://github.com/scverse/scvi-tools/issues/3289
https://github.com/scverse/scvi-tools/issues/3267

**@ori-kron-wis:** maybe better to add a changlog

## #3297: fix: removed verbose from ReduceLROnPlateau to meet new torch version needs
**PR:** #3297 | **Last activity:** 2025-07-23T12:00:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-04-24 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3297

## #3389: docs: update Tahoe100M cells tutorial
**PR:** #3389 | **Last activity:** 2025-07-06T13:03:13Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-06-22 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3389

## #3284: fix: bring back cellxgene-census to pyproject under tag "file_sharing"
**PR:** #3284 | **Last activity:** 2025-07-06T11:43:43Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-04-07 | **Labels:** on-merge: backport to 1.3.x, internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3284

## #3280: fix: changed the tqdm to track with a silent option in all models
**PR:** #3280 | **Last activity:** 2025-06-30T12:00:23Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-04-01 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3280

## #3394: Update _utils.py
**PR:** #3394 | **Last activity:** 2025-06-26T08:16:33Z
**State:** merged | **Author:** @lukketotte | **Comments:** 0 | **Created:** 2025-06-24 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3394

typo in warning

## #3265: add filterable tutorial list
**PR:** #3265 | **Last activity:** 2025-06-24T02:00:10Z
**State:** closed | **Author:** @lordy5 | **Comments:** 0 | **Created:** 2025-03-20 | **Labels:** tutorials, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3265

Added sphinx directives to allow for filterable lists. Still need to create the actual list.

## #3246: feat: TQDM to transform_batch for loop & Update to WIS AWS S3
**PR:** #3246 | **Last activity:** 2025-06-22T14:30:35Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 3 | **Created:** 2025-03-11 | **Labels:** private tests, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3246

**@canergen on `src/scvi/external/contrastivevi/_model.py`:** @ori-kron-wis: Michal was complaining about this, as it prints quite a lot. Revert?

**@ori-kron-wis on `src/scvi/external/contrastivevi/_model.py`:** It was here at first place cause she didn't know how long it will take, however since it prints a lot, I added a follow up PR that has a silence parameter which is True by default.

**@ori-kron-wis on `src/scvi/external/contrastivevi/_model.py`:** https://github.com/scverse/scvi-tools/pull/3280

## #3269: feat: Add use_observed_lib_size to scvi/scanvi
**PR:** #3269 | **Last activity:** 2025-06-22T12:08:50Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-03-24 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3269

## #3257: docs: general fixes to docs + expose SHAP params
**PR:** #3257 | **Last activity:** 2025-06-17T08:00:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-03-18 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3257

**@ori-kron-wis:** added here also the exposing of SHAP params and putting tune tests under label

## #3248: fix: fix with es bug for semisupervised data splitter
**PR:** #3248 | **Last activity:** 2025-06-11T16:30:16Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-03-13 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3248

## #3377: Feat: DestVI-2 Model
**PR:** #3377 | **Last activity:** 2025-06-08T07:42:50Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-06-08 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3377

## #3323: ci: make next version on main
**PR:** #3323 | **Last activity:** 2025-06-08T07:06:56Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-05-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3323

bump next version

## #3187: add additional features to tutorial index page
**PR:** #3187 | **Last activity:** 2025-06-03T19:06:11Z
**State:** closed | **Author:** @lordy5 | **Comments:** 0 | **Created:** 2025-02-12 | **Labels:** tutorials, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3187

- [x] Add tags
  - [x] Create tag functionality
  - [x] Assign tags to tutorials
- [x] Reorder tutorials in a logical way
- [x] Add description for each tutorial
  - [x] Fix documents structure by directly linking to tutorials
  - [x] Fix listing of links
  - [x] Add widget/bracket for each tutorial to organize
- [ ] Add search feature
- [x] Add description for each group

## #3233: docs: general updates
**PR:** #3233 | **Last activity:** 2025-06-02T12:30:35Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-03-04 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3233

## #3066: feat(external): implement METHYLANVI for scBS-seq data
**PR:** #3066 | **Last activity:** 2025-06-01T13:00:15Z
**State:** merged | **Author:** @ethanweinberger | **Comments:** 27 | **Created:** 2024-12-03 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3066

@canergen per our email exchange, this PR adds my MethylANVI model implementation within `scvi.external.methylvi`.

**@ethanweinberger:** Hi @canergen @ori-kron-wis

I'm removing the draft label here for now to get your feedback before proceeding further on this PR. In short, the goal of this PR is to add an implementation of the MethylANVI (MethylVI + scANVI) model from the MethylVI manuscript. Beyond just the code necessary for MethylANVI, I've also created some new mixin's to capture shared functions between models and avoid too much code duplication; if it's easier for you I'm happy to move these to separate PRs. I provide more details below:

* MethylANVI model and module classes can be found in `scvi/external/methylvi`. To avoid duplicating shared functions between MethylVI/MethylANVI (e.g. `get_normalized_methylation`) I added a `BSSeqMixin` class in `external/methylvi/_base_components.py`. The `BSSeqMixin` essen …

**@canergen on `src/scvi/external/methylvi/_base_components.py`:** Why this limitation? It's anyhow only accessible with MuData?

**@canergen on `src/scvi/external/methylvi/_base_components.py`:** Other file?

**@canergen on `src/scvi/external/methylvi/_model.py`:** Addition to scANVI? Makes sense.

**@canergen on `src/scvi/external/methylvi/_model.py`:** Do we need it here? This was for backward compatibility in scANVI.

**@canergen on `src/scvi/external/methylvi/_model.py`:** It should be always legit.

**@canergen on `src/scvi/external/methylvi/_model.py`:** Do list comprehension?

**@canergen on `src/scvi/external/methylvi/_model.py`:** I thought we deviced for MuData?

**@canergen on `src/scvi/external/methylvi/_module.py`:** Put it in two files?

**@canergen on `src/scvi/external/methylvi/_module.py`:** Methyl should be in here. Currently it's the acronym for scANVI

**@canergen on `src/scvi/external/methylvi/_module.py`:** Could we inherit the classifier from scANVI?

**@canergen:** I like the idea of a SemisupervisedMixin class especially as we'll add more semisupervised models soon'ish. Predict should best case be part of it. However, the input to the classifier is slightly different for both scANVI and methylANVI. I'm also thinking about whether we should also abstract the module code for semisupervised models.
@ori-kron-wis can you also review this code? And provide your ideas on it?

**@ori-kron-wis:** Im in favor of reducing code duplications and having BSSeq & SemisupervisedTraining mixins.

I would suggest, as you both already pointed out, that as we expect more models, that are currently under development with "current" scanvi code, to use the SemisupervisedTraining mixin, I would create a new PR just for the scanvi changes here and concentrate only on Methylanvi in this PR, so our future integration will be easier.
The scanvi PR can be checked out from this branch.

It will have some code duplications for now until all other models will move also to SemisupervisedTrainingmixin (and probably expand it beyond methylvi).

I also validated the scnavi changes here, and it looks the same as before.

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** Fixed

**@ethanweinberger on `src/scvi/external/methylvi/_module.py`:** Done! The two modules can now be found in `_methylvi_module.py` and `_methylanvi_module.py`. For consistency I also split the two models into separate files (`_methylvi_model.py` and `_methylanvi_model.py`).

**@ethanweinberger on `src/scvi/external/methylvi/_module.py`:** Thanks for the catch! Fixed.

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** What do you mean here? The `use_posterior_mean` parameter is already present in scANVI.

**@ethanweinberger on `src/scvi/external/methylvi/_module.py`:** Ideally we would reuse the function from scANVI. Per @ori-kron-wis's comments I believe for now we should leave this as-is and clean it up in a subsequent PR with the SemisupervisedMixin.

**@ethanweinberger on `src/scvi/external/methylvi/_base_components.py`:** Fair enough. I've removed this comment in the latest version.

**@ethanweinberger:** Hi @canergen @ori-kron-wis. Happy new year! I just finished modifying this PR to address your comments (including reverting the previous changes to scANVI). Tests are currently failing, but the failures appear unrelated to this PR (the tests are related to general data loading functions).

@canergen per your suggestion I added a `predict` function to the `SemisupervisedMixin` class. I tried to make the function flexible to handle different numbers of inputs without requiring too many changes in other classes (see my comments). Let me know what you think! I'd also be happy to add a corresponding semisupervised module mixin to this PR, or I can open another PR after to avoid putting too much in one PR.

**@ethanweinberger on `src/scvi/model/base/_training_mixin.py`:** @canergen This line is the main change to allow the `predict` function to be reused across models with different numbers of "data inputs" (e.g. mc + cov for BS-seq vs just RNA counts for RNA-seq).

It comes at the cost of requiring that a new field (`data_input_keys`) be specified in the module class, but this would enable more code re-use for semisupervised models.

**@ori-kron-wis:** @ethanweinberger thanks!
The fail tests are a result of scipy version update integration issue with anndata. I noticed them.
https://github.com/scverse/anndata/issues/1811. Tests will fail until they will release their fix.

**@ori-kron-wis on `src/scvi/model/base/_training_mixin.py`:** wouldn't something more generic such as:
data_inputs = {key: inference_inputs[key] for key in inference_inputs.keys() if key not in ['batch_index', 'cont_covs', 'cat_covs']}
will cover any model case in this mixin

**@canergen on `src/scvi/external/methylvi/_methylanvi_module.py`:** I thought we wanted to have one global class for these functions?

**@ori-kron-wis on `src/scvi/external/methylvi/_methylanvi_module.py`:** we will add it in another PR once this is merged

**@ori-kron-wis:** @ethanweinberger, we are merging this branch. If you can add a tutorial on this/extension to the already existing tutorial, it will be awesome. Thanks!

**@ethanweinberger:** @ori-kron-wis @canergen thank you so much for pushing this through! I've added updating the tutorial to my to-do list.

## #3225: docs: update sysvi docs and images
**PR:** #3225 | **Last activity:** 2025-05-31T13:30:09Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2025-03-02 | **Labels:** Still Needs Manual Backport, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3225

@Hrovatin

**@Hrovatin:** @ori-kron-wis thank you for taking care of it.

## #3224: Update trademark and numfocus
**PR:** #3224 | **Last activity:** 2025-05-29T14:00:44Z
**State:** merged | **Author:** @melonora | **Comments:** 0 | **Created:** 2025-02-28 | **URL:** https://github.com/scverse/scvi-tools/pull/3224

## #3178: second possibility of updated tutorials index page
**PR:** #3178 | **Last activity:** 2025-05-29T05:00:06Z
**State:** closed | **Author:** @lordy5 | **Comments:** 5 | **Created:** 2025-02-10 | **Labels:** tutorials, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3178

**@lordy5:** ![Screenshot 2025-02-10 at 9 39 53 AM](https://github.com/user-attachments/assets/c86c7fa2-eaca-4797-b119-e7924833c570)

**@canergen:** Best one of the three style-wise. I don't think it will get much nicer. It will be essential to add describing text to the tutorials to make navigation easier. Maybe we disable the whole list on the left and also make it expandible subheaders.

**@lordy5:** ![Screenshot 2025-02-11 at 2 10 44 PM](https://github.com/user-attachments/assets/f9a2c2dc-f0bf-408b-8aff-fc43bed45b46)
I fixed the sidebar so it is hierarchical again, although the dropdowns look slightly different because of some changes I had to make. I will probably include the remaining changes on a new branch since things will be significantly different. Do we want to use this version while I'm working on the other features?

**@canergen:** Do you need to have the headings twice? Fine with me, just trying to understand whether it's some effort to have it flat within each section.

**@lordy5:** > Do you need to have the headings twice? Fine with me, just trying to understand whether it's some effort to have it flat within each section.

I was trying to fix this but couldn't find a simple way without manually linking each tutorial instead of using the table of contents directive. I could do this but not sure if it's worth it since things will be changed a lot soon.

## #3168: feat: scib-autotune
**PR:** #3168 | **Last activity:** 2025-05-28T14:00:51Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 21 | **Created:** 2025-01-28 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3168

re open the scib-autotune branch
see: https://github.com/scverse/scvi-tools/pull/2593
https://github.com/scverse/scvi-tools/pull/2517

**@canergen on `src/scvi/train/_callbacks.py`:** Needs to go into the CallBack. Don’t make it default.

**@canergen on `src/scvi/train/_callbacks.py`:** Doesn’t need X. We should be able to run it on some custom indices. It’s otherwise to expensive quickly.

**@ori-kron-wis on `src/scvi/train/_callbacks.py`:** This is just an initial draft. No need to review yet.

**@canergen on `src/scvi/autotune/_experiment.py`:** Complete function documentation. What's num rows to select?

**@canergen on `src/scvi/autotune/_experiment.py`:** I don't get this line?

**@canergen on `src/scvi/autotune/_experiment.py`:** Does it return a single metric? How are different metrics executed?

**@canergen on `src/scvi/autotune/_experiment.py`:** would be nice to change this directly in scib-metric. New argument for single metric.

**@canergen on `src/scvi/autotune/_experiment.py`:** 100 should be to few. Should be 5k? Have you benchmarked it on real data

**@canergen on `src/scvi/autotune/_experiment.py`:** What's the difference between metrics and metric?

**@canergen on `src/scvi/autotune/_experiment.py`:** remove comment. fine like this.

**@canergen on `src/scvi/train/_trainingplans.py`:** this can be very memory intensive.

**@canergen on `src/scvi/train/_trainingplans.py`:** subsampling should be to the same cells in a ray tune run. Maybe expose the indices instead? It would also make it more flexible to e.g. set one single dataset as scib cells.

**@ori-kron-wis on `src/scvi/autotune/_experiment.py`:** See what is the metric_name_cleaner dict in scib_metrics/benchmark/_core.py.
The idea is that the user tells which metric to optimize the tuning by.
It can be any metric in the scib-metrics list. Here Im just checking that the metric exists in the list and according to this decide which metrics to calculate (selecting the flags in BioConservation and BatchCorrection) and if we are to optimize and aggregated metric, than the whole vector will be turned on (this is the default of course).

**@ori-kron-wis on `src/scvi/autotune/_experiment.py`:** no. but of course 100 is low, Ill change that, for tests purpose will keep it small.

**@ori-kron-wis on `src/scvi/autotune/_experiment.py`:** its the number of random rows we want to perform the scib metric calculation based on

**@ori-kron-wis on `src/scvi/autotune/_experiment.py`:** actually we dont have to even do that and just stick to the metric name

**@ori-kron-wis on `src/scvi/autotune/_experiment.py`:** no difference. will change how its looks.

**@ori-kron-wis on `src/scvi/train/_trainingplans.py`:** We dont really need X. Ill change that and Ill add the option to input specific indices

**@ori-kron-wis on `src/scvi/autotune/_experiment.py`:** waiting with this for now

**@ori-kron-wis on `src/scvi/train/_trainingplans.py`:** also remember that this while mechanism works only if we set to scib tune

**@canergen (review, approved):** We should allow for custom indices to evaluate scib on (expose index argument and only  use random indices if it is None).

## #3200: docs: Adding common use cases
**PR:** #3200 | **Last activity:** 2025-05-28T12:30:23Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 15 | **Created:** 2025-02-23 | **Labels:** Still Needs Manual Backport, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3200

**@canergen on `docs/user_guide/use_case/custom_dataloaders.md`:** able=enable
RAM=memory

**@canergen on `docs/user_guide/use_case/custom_dataloaders.md`:** would like = offer custom dataloaders (MappedCollection exists).
also without dataloader data can be on disk but inefficient. We increase efficiency for data on disk and enable data on cloud storage

**@canergen on `docs/faq.md`:** Add something to the callback description to say it requires extra scrutiny and folks should check when it failed (first few epochs=likely bad model).

**@canergen on `docs/user_guide/use_case/custom_dataloaders.md`:** change:
thus enable us to expand the sizes of dataset that we can train our models based on while not being limited by the amount of memory that we have -> which enables training on a group of AnnData datasets and allows training on datasets that are to large for the amount of memory.

**@canergen on `docs/user_guide/use_case/downstream_analysis_tasks.md`:** Add citation to https://decoupler-py.readthedocs.io/en/latest/notebooks/bulk.html#Differential-expression-analysis.

**@canergen on `docs/user_guide/use_case/downstream_analysis_tasks.md`:** add reference.

**@canergen on `docs/user_guide/use_case/downstream_analysis_tasks.md`:** scvi-hub citation.

**@canergen on `docs/user_guide/use_case/downstream_analysis_tasks.md`:** refer to class LDVAE.

**@canergen on `docs/user_guide/use_case/downstream_analysis_tasks.md`:** citation.

**@canergen on `docs/user_guide/use_case/downstream_analysis_tasks.md`:** cite MrVI

**@canergen on `docs/user_guide/use_case/multi_gpu_training.md`:** can you explain the x-axis.

**@canergen on `docs/user_guide/use_case/multi_gpu_training.md`:** we should likely fix this behavior in the near future and note it as a to-do (after custom dataloader).

**@ori-kron-wis on `docs/user_guide/use_case/downstream_analysis_tasks.md`:** not sure how related here

**@canergen on `docs/user_guide/use_case/downstream_analysis_tasks.md`:** Use cases of scVI DE are not totally obvious as pseudobulk performs better. The use cases in scVI-hub are still convincing (reference powered DE and DE without data access).

**@ori-kron-wis on `docs/user_guide/use_case/downstream_analysis_tasks.md`:** will add in another PR

## #3203: feat: Add generic support for Vamp and MoG prior
**PR:** #3203 | **Last activity:** 2025-05-27T17:00:30Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2025-02-23 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3203

## #3193: Support of dask arrays in AnnTorchDataset.
**PR:** #3193 | **Last activity:** 2025-05-27T17:00:27Z
**State:** merged | **Author:** @LArnoldt | **Comments:** 2 | **Created:** 2025-02-18 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3193

Dask Array Support has been added to AnnData in the recent years (see e.g. https://anndata.readthedocs.io/en/latest/tutorials/notebooks/anndata_dask_array.html). The commit adds dask array support for the AnnTorchDataset.

**@canergen on `src/scvi/data/_anntorchdataset.py`:** Why do we compute for sparse data? Rest LGTM.

**@LArnoldt on `src/scvi/data/_anntorchdataset.py`:** You are right. This is not needed. Also added dask to the requirements.

## #3214: docs: general updates to docs and tests
**PR:** #3214 | **Last activity:** 2025-05-27T13:00:13Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-02-26 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3214

## #3204: docs: SysVI docs
**PR:** #3204 | **Last activity:** 2025-05-26T11:30:16Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 4 | **Created:** 2025-02-24 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3204

@Hrovatin feel free to add a model description to /Users/orikr/PycharmProjects/scvi-tools/docs/user_guide/models/sysvi.md, in this PR

**@Hrovatin:** @ori-kron-wis thank you very much.
I see many of the other models have small tutorials in the md file and a lot of additional theory behind it. What would be your general guide on how much info we should add here, especially since we have a detailed tutorial in notebook.

**@ori-kron-wis:** @Hrovatin , well, it's up to you.
While the tutorial aim is to show an end-to-end typical use case of your model, the model description aim is to have a more theoretical background on it (see some other example, usually we expect to see advantages & limitations of model , the generative and inference processes scheme and tasks it can perform).
I can see your tutorial has some theoretical parts, it's fine, they can have some overlap between them.

As I said, it's up to you, we do have other external models with no theoretical background in RTD, which is a bit pitty, as it reduces the chances of users to really adopting the model.

**@Hrovatin:** @ori-kron-wis I added the model description here https://github.com/Hrovatin/scvi-tools/blob/Ori-sysvi-docs-ready/docs/user_guide/models/sysvi.md

Should I open a new PR for it?

The description I decide on is more general (without strict mathematical formulation) to appeal to users without CS background.

Also, I was not able to build the docs due to error with:

```
Extension error (sphinx.ext.autosummary):
Handler <function process_generate_options at 0x105df6d40> for event 'builder-inited' threw an exception (exception: no module named scvi.autotune)
```
So please have a look that the two added images display properly.

**@ori-kron-wis:** @Hrovatin thanks! looks great. I will take care on putting this in our RTD.

## #3189: fix: MrVI MixtureSameFamily log probability fixed
**PR:** #3189 | **Last activity:** 2025-05-24T20:30:06Z
**State:** merged | **Author:** @justjhong | **Comments:** 9 | **Created:** 2025-02-13 | **Labels:** optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/3189

Fixes https://github.com/scverse/scvi-tools/issues/3188.

This PR fixes the issue in both the `get_aggregated_posterior` function as well as the Mixture of Gaussians prior.

Tested on tutorial: integration remains the same, differential abundance results now take a much larger range as expected (see issue). To mitigate spikiness in favor of the sample of origin's covariate, we added the default omit_original_sample=True to avoid incorporating the sample of origin's log prob into the calculation.

CC @rastogiruchir

**@PierreBoyeau on `src/scvi/external/mrvi/_module.py`:** snippet to double-check it works in `loss` (it works):

```
        pu = generative_outputs["pu"]

        # approach 1: below is the reference implementation of the log_prob of the mixture distribution
        log_pu = generative_outputs["pu"].log_prob(inference_outputs["u"])

        # approach 2: manual computation of the log_prob of the mixture distribution
        mixing_distribution = pu._mixing_distribution
        component_distribution = pu._component_distribution
        pk = mixing_distribution.probs
        mus = component_distribution.base_dist.loc
        stds = component_distribution.base_dist.scale

        pu_k = dist.Normal(mus, stds)
        log_pu_k = pu_k.log_prob(inference_outputs["u"][:, None, :]).sum(-1)
        log_pk = jnp. …

**@PierreBoyeau on `src/scvi/external/mrvi/_model.py`:** Add inline comments to clarify shapes

**@PierreBoyeau (review, approved):** LGTM

**@PierreBoyeau on `src/scvi/external/mrvi/_model.py`:** I would be more precise. "If true, each cell' sample-of-origin is discarded to compute aggregate posteriors."

**@PierreBoyeau on `src/scvi/external/mrvi/_model.py`:** ```suggestion
                sel_log_probs = log_probs_arr.log_probs.loc[{"sample": cov_samples}].values  # shape (n_cells, n_samples_in_group)
```

**@PierreBoyeau on `src/scvi/external/mrvi/_model.py`:** ```suggestion
                    )  # virtually discards samples-of-origin from aggregate posteriors
```

**@PierreBoyeau on `src/scvi/external/mrvi/_model.py`:** If this is exact duplicate from above, should we create a private function to mask these out?

**@PierreBoyeau (review, approved):** Looks good to me, see comments!

**@PierreBoyeau:** Quick observations:

- These changes do not seem to affect the performed analyses conducted in the paper. Here are the log ratios (COVID vs  healthy) from the **complete** Haniffa dataset, showing a similar behavior as in the MrVI manuscript.
![image](https://github.com/user-attachments/assets/2d3d12be-438a-4862-84d9-29bbde360a44)
- That being said, these log ratios seem slightly different when computed on the drastically subsampled Haniffa dataset. If similar issues are reported on small datasets, we might want to explore options to smooth log ratios then.

## #3195: feat: SysVI for cycle consistency loss and VampPrior.
**PR:** #3195 | **Last activity:** 2025-05-24T09:30:06Z
**State:** merged | **Author:** @canergen | **Comments:** 5 | **Created:** 2025-02-19 | **Labels:** on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3195

@Hrovatin @moinfar superseding #2421. I harmonized the code more to other scvi-tools models. I don't think it should change anything in terms of output but happy if you run a small test case once. This is ready to be merged otherwise and I'll go ahead and merge it next week.

**@Hrovatin:** Thank you very much. I will re-run [the tutorial](https://github.com/Hrovatin/scvi-tutorials/blob/main/scrna/sysVI.ipynb) on this branch in the next few days.

**@Hrovatin on `src/scvi/external/sysvi/_base_components.py`:** This line is causing err in tutorial. This did not happen before these latest changes and not in any of our numerous benchmarks.



However, would expect that something else is causing this

Please try running https://github.com/Hrovatin/scvi-tutorials/blob/stable/scrna/sysVI.ipynb as it has non-synthetic data.

```
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[5], line 5
      3 # Train
      4 max_epochs = 200
----> 5 model.train(
      6     max_epochs=max_epochs,
      7     check_val_every_n_epoch=1,
      8 )

File ~/Documents/GitHub/scvi-tools-Hrovatin/src/scvi/external/sysvi/_model.py:145, in SysVI.train(self, plan_kwargs, **train_kwargs)
    143 tra …

**@Hrovatin (review, changes requested):** It seems like the changes broke something numerically. Any ideas why?

**@canergen:** @Hrovatin merging the encoder dictionaries was wrong after changing it (see commit) the performance looks fine in the tutorial.
<img width="549" alt="Screenshot 2025-02-22 at 9 56 01 PM" src="https://github.com/user-attachments/assets/da93561c-8b54-401f-9875-5e733a28f5e3" />

**@Hrovatin:** @canergen thank you for resolving.

I also updated tutorial (see https://github.com/scverse/scvi-tutorials/pull/212). - Would be great if the [tutorial](https://github.com/Hrovatin/scvi-tutorials/blob/main/scrna/sysVI.ipynb) could now be added to scvi tutorials

## #3146: fix: vmap False by default
**PR:** #3146 | **Last activity:** 2025-05-21T16:00:26Z
**State:** merged | **Author:** @PierreBoyeau | **Comments:** 6 | **Created:** 2025-01-14 | **Labels:** Still Needs Manual Backport | **URL:** https://github.com/scverse/scvi-tools/pull/3146

Fixes #3145, #3166

**@canergen:** @PierreBoyeau please provide an update about the use case with 1k samples?

**@justjhong on `.gitmodules`:** why is this deleted?

**@justjhong on `src/scvi/external/mrvi/_model.py`:** great idea. can you expand on the docstring with the Adata parameter? since it relies on _scvi_sample, it requires it have setup anndata called on it. Maybe, we can just call validate_anndata in the first line of this function.

**@justjhong (review, commented):** Looks great, thanks for addressing the numpy issue as well. One important comment on why the notebook submodule is deleted, and one minor comment. let me know when i can look again for approval

**@PierreBoyeau:** > Looks great, thanks for addressing the numpy issue as well. One important comment on why the notebook submodule is deleted, and one minor comment. let me know when i can look again for approval

Hi Justin, I have no idea how I managed to delete `.gitmodules`, I reverted the change. I also improved the docstring, including adding a comment, to `update_sample_info`, thanks!

**@justjhong (review, approved):** LGTM

## #3196: fix: Sample observed variables in pyro
**PR:** #3196 | **Last activity:** 2025-05-21T13:00:24Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2025-02-20 | **URL:** https://github.com/scverse/scvi-tools/pull/3196

## #3125: feat: Adding multiGPU option to SCANVI
**PR:** #3125 | **Last activity:** 2025-05-21T11:30:18Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 6 | **Created:** 2025-01-07 | **Labels:** Still Needs Manual Backport, multiGPU tests | **URL:** https://github.com/scverse/scvi-tools/pull/3125

**@ori-kron-wis:** Running multigpu scanvi on an interactive session is not simple, because we usually need to train scvi first and then init the scanvi from it.
Better to do it all in one script and not from jupyter, but if we have to do in jupyter or other interactive shells (which make sense in order to see figures), we can do it in 2 different sessions (while saving and loading the scvi model using cpu) or 1 session but then to train the scvi with cpu. but we cant have scvi and scanvi running on the same interactive session with multiGPU (this is a lightning issue)

**@ori-kron-wis:** another caveat is that it cant run with early stopping callbacks (and some models, like totalvi, run it by default), so we disable it for DDP.

**@ori-kron-wis:** In order to run a multi-GPU training in an interactive session, like JupyetNB, the strategy should be:"ddp_notebook_find_unused_parameters_true", in such case, however, we cant see the model.history

**@canergen:** Does scANVI now work with partially labeled data? Does the subsample callback work? I don't see any code changes for those so I assume yes?

**@canergen:** We should mention it in the tutorial where things are changed now that this uses multi-GPU. We should create a page in our docs discussing multi-GPU.

**@ori-kron-wis:** > Does scANVI now work with partially labeled data? Does the subsample callback work? I don't see any code changes for those so I assume yes?

Yes. as discussed, we are having trouble seeing multigpu ddp running on pytest on remote servers. It works by just running Python scripts end to end in the multiGPU server or in a notebook (I might return to dig into this in the future). So right now, all is manually checked, and yes, it can work with partially labeled data or not.

The resampling works. the change was not in its callback itself or its sub-functions but in the fact of how dataloaders were concatenated when using ddp, this is seen in the changes done for files semi and concat dataloaders in the case of DDP use.

## #2421: Adding model with cycle consistency and VampPrior
**PR:** #2421 | **Last activity:** 2025-05-20T14:30:11Z
**State:** closed | **Author:** @Hrovatin | **Comments:** 108 | **Created:** 2024-01-19 | **Labels:** cuda tests, P1 | **URL:** https://github.com/scverse/scvi-tools/pull/2421

Closes https://github.com/scverse/scvi-tools/issues/2383

**@martinkim0 (review, commented):** Hey, thanks for putting in this PR! A couple of high-level comments for now.

Could you restructure the files as follows?
- `csi/model/_model.py` -> `csi/_model.py`
- `csi/model/_utils.py` -> `csi/_utils.py`
- `csi/module/_module.py` -> `csi/_module.py`
- `csi/module/_priors.py` -> `csi/_priors.py`
- `csi/nn/_base_components.py` -> `csi/_components.py`
- `csi/train/_trainingplans.py` -> `csi/_trainingplans.py`
- Refactor `csi/module/_module.py` to use `scvi.module.base.LossOutput` instead of our previous `LossRecorder` and remove `csi/module/_loss_recoder.py`
- If the plan is to directly inherit from `UnsupervisedTrainingMixin` without any major changes except setting `_training_plan_cls`, this can be done within `_model.py` by directly subclassing `UnsupervisedTrainingMixin` an …

**@martinkim0 on `scvi/external/csi/model/_training.py`:** This can be achieved by passing in `num_sanity_val_steps` to our `Trainer`

**@martinkim0 on `scvi/external/csi/model/_model.py`:** Needs docstring

**@martinkim0 on `scvi/external/csi/model/_model.py`:** We typically put the docstring for `__init__` below `class Model(...`

**@martinkim0 on `scvi/external/csi/model/_model.py`:** ```suggestion
            AnnData object that has been registered via :meth:`~scvi.external.SysVI.setup_anndata`.
```

**@martinkim0 on `scvi/external/csi/model/_model.py`:** Rename to `get_latent_representation` for consistency with our other models

**@martinkim0 on `scvi/external/csi/model/_model.py`:** Would it be possible to rename this to `batch_key` for consistency with our other models, but explain in the docstring what should be expected in this field?

**@martinkim0 on `scvi/external/csi/module/_module.py`:** This docstring also needs to be directly below `class Module(...`

**@martinkim0 on `scvi/external/csi/module/_module.py`:** Needs to use `scvi.module.base.LossOutput`, should be a small change

**@martinkim0 on `scvi/external/csi/model/_model.py`:** Needs a more descriptive name, _e.g._, SysVI

**@martinkim0 on `scvi/external/csi/module/_module.py`:** Needs a more descriptive name, _e.g._, `SysVAE`

**@Hrovatin:** I added changes and adapted tutorial accrordingly

**@martinkim0:** Thanks for addressing the comments! I'll take another pass at it soon.

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** Need documentation

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** Will not render correctly in the documentation - `VarEncoder` needs to be added to `__init__.py`

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** Same here

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** Same here

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** ```suggestion
        var_mode: Literal["sample_feature", "feature", "linear"] = "feature",
```

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** Since this class is similar to the existing implementation of `FCLayers`, could you refactor `Layers` so that it subclasses `FCLayers` and overrides methods as needed? This will make it clearer what's different about this implementation as well as remove duplicate code in `inject_into_layer` and `set_online_update_hooks`, as it looks like these methods are identical to the original

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** Needs documentation

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** Could you format this similar to how it is done [here](https://github.com/scverse/scvi-tools/blob/main/scvi/model/_scvi.py#L65-L70)?

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** Probably a good idea to make this an adjustable parameter as we've experienced numerical stability issues with the exponential.

**@martinkim0 on `scvi/external/sysvi/_model.py`:** ```suggestion
from typing import Literal
```

**@martinkim0 on `scvi/external/sysvi/_model.py`:** Is it still necessary to have this part of the code? One way around this would be to make `SysVI` inherit from `UnsupervisedTrainingMixin` and then set `_training_plan_cls = TrainingPlanCustom` directly in it.

**@martinkim0 on `scvi/external/sysvi/_model.py`:** ```suggestion
        n_prior_components: int = 5,
```

**@martinkim0 on `scvi/external/sysvi/_model.py`:** Preferable to access this via the `AnnDataManager` API

**@martinkim0 on `scvi/external/sysvi/_model.py`:** Same here

**@martinkim0 on `scvi/external/sysvi/_model.py`:** ```suggestion
```

**@martinkim0 on `scvi/external/sysvi/_model.py`:** =
```suggestion
```

**@martinkim0 on `scvi/external/sysvi/_model.py`:** nit:
```suggestion
    @torch.inference_mode()
```

**@martinkim0 on `scvi/external/sysvi/_model.py`:** ```suggestion
```

**@martinkim0 on `scvi/external/sysvi/_model.py`:** ```suggestion
```

**@martinkim0 on `scvi/external/sysvi/_model.py`:** ```suggestion
```

**@martinkim0 on `scvi/external/sysvi/_module.py`:** Needs typing

**@martinkim0 on `scvi/external/sysvi/_module.py`:** Needs typing

**@martinkim0 on `scvi/external/sysvi/_priors.py`:** Need typing

**@martinkim0 on `scvi/external/sysvi/_priors.py`:** ```suggestion
        trainable_priors: bool = True,
```

**@martinkim0 on `scvi/external/sysvi/_priors.py`:** ```suggestion
    def kl(self, m_q: torch.Tensor, v_q: torch.Tensor, z: torch.Tensor = None):
```

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** ```suggestion
    def __init__(self, size: int, cov_embed_dims: int = 10, normalize: bool = True):
```

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** ```suggestion
    def forward(self, x: torch.Tensor, cov: torch.Tensor | None = None):
```

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** Have there been edge case values other than NaNs?

**@martinkim0 on `scvi/external/sysvi/_base_components.py`:** ```suggestion
```

**@martinkim0 on `scvi/external/sysvi/_model.py`:** ```suggestion
        AnnData object that has been registered via :meth:`~scvi.external.SysVI.setup_anndata`.
```

**@martinkim0 on `scvi/external/sysvi/_model.py`:** ```suggestion
        Keyword args for :class:`~scvi.external.sysvi.SysVAE`
```
Also need to add `SysVAE` to `__init__.py`

**@martinkim0 on `scvi/external/sysvi/_model.py`:** What other checks would you like to implement here?

**@martinkim0 on `scvi/external/sysvi/_model.py`:** ```suggestion
        predicted = torch.cat(predicted).cpu()

        if as_numpy:
            predicted = predicted.numpy()
```
So that the tensor is on CPU if `as_numpy=False`

**@martinkim0 on `scvi/external/sysvi/_model.py`:** ```suggestion
```

**@martinkim0 on `scvi/external/sysvi/_module.py`:** ```suggestion
```

**@martinkim0 on `scvi/external/sysvi/_priors.py`:** I'm getting an error that this link does not exist

**@martinkim0 (review, commented):** Some minor typing/style comments as well as implementation ones. I still don't understand all parts of the implementation so I will take another pass at this

**@Hrovatin on `scvi/external/sysvi/_model.py`:** I will re-implement _validate_anndata to do the checks that SysVI requires

**@Hrovatin on `scvi/external/sysvi/_priors.py`:** updated

**@Hrovatin:** @martinkim0 thank you for looking at it again - I added the changes as requested

**@martinkim0:** Sorry for the delay in reviewing this - hopefully taking a last pass this week and we get this merged!

**@canergen on `scvi/external/sysvi/_base_components.py`:** Can you switch this to use the Embedding class within scvi-tools. Should perform similarly and otherwise we can add options there.

**@canergen on `scvi/external/sysvi/_base_components.py`:** Can you provide in the documentation more insights than cross-reference?

**@canergen on `scvi/external/sysvi/_base_components.py`:** I dislike nan_to_num. It's numerically unstable but gives the user no good insight of this issue. Can you describe the type of None errors that you are getting.

**@canergen on `scvi/external/sysvi/_base_components.py`:** Inheriting this will make it also easier for us to add new functionality to sysVI. Are there issues with the FClayers class?

**@canergen on `scvi/external/sysvi/_base_components.py`:** Reformat documentation. This provides a better formatting in sphynx.

**@canergen on `scvi/external/sysvi/_base_components.py`:** Up.

**@canergen on `scvi/external/sysvi/_base_components.py`:** Can you define feature better (it is latent dimensions right?)

**@canergen on `scvi/external/sysvi/_base_components.py`:** Please try to avoid nan_to_num

**@canergen on `scvi/external/sysvi/_model.py`:** Up.

**@canergen on `scvi/external/sysvi/_model.py`:** Not sure I get this one. The length of this array would be n_prior_components?

**@canergen on `scvi/external/sysvi/_model.py`:** Does this require an assert statement about the shape if it is not None.

**@canergen on `scvi/external/sysvi/_model.py`:** See our other models.

**@canergen on `scvi/external/sysvi/_model.py`:** What's the purpose of getting latent codes from the cycle pass?

**@canergen on `scvi/external/sysvi/_model.py`:** Should this always be random and not with projection to one system?

**@canergen on `scvi/external/sysvi/_model.py`:** We don't output torch values. We try to return_dist in get_latent (mean and variances). Could you add it here?

**@canergen on `scvi/external/sysvi/_model.py`:** Are all of these things not checked by the parent class?

**@canergen on `scvi/external/sysvi/_model.py`:** Can you explain this to us?

**@canergen on `scvi/external/sysvi/_model.py`:** Why is this necessary? Registry should handle it anyhow?

**@canergen on `scvi/external/sysvi/_model.py`:** We should remove these parts. They are handled by the registry and by setting up query data for new AnnData objects.

**@canergen on `scvi/external/sysvi/_module.py`:** Import from scvi Embedding class (see current scVI)

**@canergen on `scvi/external/sysvi/_model.py`:** Why do you call batch_key system?

**@canergen on `scvi/external/sysvi/_module.py`:** Why do we need the new Encoder and Decoder?

**@canergen on `scvi/external/sysvi/_module.py`:** Why not take random values? Is this inspired from literature. Please cite here.

**@canergen on `scvi/external/sysvi/_module.py`:** Why select from tensors['system'] and not all systems?

**@canergen on `scvi/external/sysvi/_module.py`:** Why does it need to be combined.

**@canergen on `scvi/external/sysvi/_module.py`:** What is this line converting?

**@canergen on `scvi/external/sysvi/_module.py`:** why new function?

**@canergen on `scvi/external/sysvi/_module.py`:** Does this diverge? Adding clamping here or an offset to stds might be more stable.

**@canergen on `scvi/external/sysvi/_module.py`:** Requires some thinking to rewrite this function. It's currently quite clunky and likely slow for the performed task.

**@canergen on `scvi/external/sysvi/_module.py`:** Why? It should be implemented here so more downstream functions work with sysVI.

**@canergen on `scvi/external/sysvi/_module.py`:** Why is the dictionary sometimes none?

**@canergen on `scvi/external/sysvi/_priors.py`:** Why compare single Gaussian and not Mixture-of-Gaussian likelihood? Cite the work you are using here.

**@canergen on `scvi/external/sysvi/_trainingplans.py`:** Can we use kl_warmup from scvi-tools for this?

**@canergen on `scvi/external/sysvi/_trainingplans.py`:** Increase inheritance. Some of the new functions are duplicates of TrainingPlan functions.

**@canergen on `scvi/external/sysvi/_utils.py`:** Remove this function. Otherwise argue why necessary.

**@Hrovatin on `scvi/external/sysvi/_base_components.py`:** what would you suggest?

**@canergen on `scvi/external/sysvi/_base_components.py`:** Using softplus activation will be much more stable than exp. Do you need exp here for specific reasons? Clamping v would otherwise be safe (something like 20).

**@canergen on `scvi/external/sysvi/_base_components.py`:** Is this every producing Nan errors. Printing a warning if v is Nan would at least be helpful.

**@Hrovatin:** @canergen I added changes now where it was straightforward how to fix, but there are some larger design choices that would require support from someone from your side before I decide to make them - could we maybe organise a call sometime? I could meet outside work hours (so not weekdays 9am-5pm CEST).

**@canergen:** @Hrovatin I was texting you on the scverse Zulip. Pinging here as I didn't get a reply.

**@Hrovatin:** @canergen Sorry, I am no longer active there and overlooked that you responded. I sent you my personal email over zolip to arrange a meeting.

**@ori-kron-wis:** @Hrovatin there are some fixes that need to be done regarding the pre-commit ruff rules (everything that involves linting the code, formatting it etc'..) to be compatible with the rest of our repo and package.
So those errors can be found under Details in the pre-commits.co-pr test below.
Once this is fixed we can continue.
LMK if you need help.

**@Hrovatin:** The changes I pushed today are not yet ready for review. Missing docs, cleanup, and test on real data.

**@Hrovatin:** @canergen @ori-kron-wis The PR is now ready for review.

@ori-kron-wis Can you help me fix the cuda test err? For some reason, it can not import SysVI, although for me, it works locally. I also was not able to test on GPU since I only have MacOS access and I get the err where mps is detected but not used. - If you have any solutions for that also please let me know.

**@canergen on `src/scvi/external/sysvi/_base_components.py`:** Do you still need nan_to_num if you use here a softplus activation? You should consider changing it. It's just for backward compatibility still exp in scvi.

**@canergen on `src/scvi/external/sysvi/_model.py`:** Does it need it's own get_latent_representation or can it inherit from VAEMIXIN class?

**@canergen:** First look, looks good. Two comments. Should we wait for FClayers to be compatible and then use FClayers? Or do you think it will anyhow not work?

**@Hrovatin:** The FCLayers I use now are the a base for the suggestion that you are working of so it should work with minor modifications in how API is accessed in SysVI. If that is planned to be finished soon then lets wait, but otherwise I suggest merging so that we finally get it in main and then switching afterwards


Also @canergen can you please help with tests. I can not check code on GPU locally (don't have any) and the CI tests fail - I think not due to my side as I can make the below  import
```________________________________ ERROR collecting tests/external/sysvi/test_sysvi.py __________________________________
ImportError while importing test module '/__w/scvi-tools/scvi-tools/tests/external/sysvi/test_sysvi.py'.
Hint: make sure your test modules/packages have valid Python names.
Trac …

**@Hrovatin:** @canergen I think that all the requests that could be solved at this time were implemented. I would very much appreciate it if we could resolve this, as having this as PR is creating double the amount of work for me since others keep using different SysVI versions from my fork and local repository.

Last thing:
Could you please help with your CI pipeline so that we can see if the tests pass? - As described before, I think there is an error on CI side not finding the SysVI imports although it works locally.

**@Hrovatin:** When running the full benchmark on the new version we realised it no longer performs as the version before changes in autumn. Will have a look at it, but I am afraid it may be one of the many "non-straightforward" changes required to re-use more of the scvi-tools code. @canergen

If that is the case I will probably give up on this PR and then people need to use the stable version of my fork, before requested changes, as I also lack capacity to work on this.

**@canergen:** See my mail. Happy to look through it once and see whether we can make it work again. Otherwise, we should close here - which would be quite unfortunate.

**@Hrovatin:** Thanks for the reminder. As also mentioned in the email reply, I will inspect the performance in more detail over the holidays and then let you know about merging/closing by early January.

**@Hrovatin:** @canergen We realized that the change in the performance was primarily due to an error in the benchmark as the interface changed rather than the changes we made to the model. We will be making some more evaluations for the revision, so maybe we can wait for these to have the full set (or merge already).

Let me know if there is something on my side you still need wrt code or if we are ready to merge from the code side.

**@Hrovatin:** @canergen With @moinfar we finally finished the new benchmarks and we are happy to share that the performance seems comparable to our original repository. We would thus ask you for a merge.

## #2826: compute DE+ and DE- separately
**PR:** #2826 | **Last activity:** 2025-05-20T08:00:28Z
**State:** closed | **Author:** @LevyNat | **Comments:** 9 | **Created:** 2024-06-03 | **Labels:** P0 | **URL:** https://github.com/scverse/scvi-tools/pull/2826

**@canergen:** Fixed the wrong behavior that we have seen in different models (high significance despite low mean LFC but high standard deviation). It still requires a release note and it would be good to check in our DE tutorial whether things are changing there. I’m not sure that the Bayes factor computation is correct @PierreBoyeau?

**@PierreBoyeau:** Hi, LGTM. I am unsure about the Bayes factor here, since we don't have two, but three competing models now(equally expressed, upreg, and downreg). I would be in favor of not computing BFs in this case.

**@canergen:** I guess it's fine to remove. I would assume we do two tests: upregulated vs rest and downregulated vs rest. We output only the winner of the test for upregulated/downregulated. I guess the corresponding Bayes factor for the returned FDR is then: `upregulated/(equally+downregulated)` or `downregulated/(equally+upregulated)`.

**@canergen on `src/scvi/model/base/_differential.py`:** Why not return probe_de?

**@LevyNat on `src/scvi/model/base/_differential.py`:** updated

**@LevyNat:** @canergen @PierreBoyeau can we merge to main?

I put the new proba_de computation in mode='change_threeway' and kept 'vanilla' as default. Just need to think about how we explain the fix in the documentation

**@canergen:** Put in other fixes, that we discussed when we met. Especially the threshold was computed wrong. Subset_idx is something that I need for resolVI and it needs to be in this function. The argument is also different now with two and three.

**@ori-kron-wis:** we need to rerun all tutorials that use DE once merged.

**@ori-kron-wis:** this branch was already merged in this PR: https://github.com/scverse/scvi-tools/pull/3144

## #3190: test: fixed several tests full path to load and save models
**PR:** #3190 | **Last activity:** 2025-05-18T11:30:12Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-02-17 | **URL:** https://github.com/scverse/scvi-tools/pull/3190

## #3180: third possibility of updated tutorials index page
**PR:** #3180 | **Last activity:** 2025-05-15T22:30:35Z
**State:** closed | **Author:** @lordy5 | **Comments:** 1 | **Created:** 2025-02-10 | **Labels:** tutorials | **URL:** https://github.com/scverse/scvi-tools/pull/3180

**@lordy5:** ![Screenshot 2025-02-10 at 10 08 14 AM](https://github.com/user-attachments/assets/1758ae86-8188-4e5a-8990-9a53832a9479)

## #3177: first possibility of updated tutorials index page
**PR:** #3177 | **Last activity:** 2025-05-15T22:30:27Z
**State:** closed | **Author:** @lordy5 | **Comments:** 1 | **Created:** 2025-02-10 | **Labels:** tutorials | **URL:** https://github.com/scverse/scvi-tools/pull/3177

**@ori-kron-wis:** very nice @lordy5 !
Im attaching an image here so we can have an idea how it turns to look like (you can do the same if there will be more PR's)
<img width="1212" alt="image" src="https://github.com/user-attachments/assets/c898ac8b-8ae4-4be8-891b-c4fca7aeb4c1" />

## #3184: ci: upper bound jax version due to mrvi slowdown
**PR:** #3184 | **Last activity:** 2025-05-13T16:00:30Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-02-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3184

close https://github.com/scverse/scvi-tools/issues/3179

## #3161: ci: ray_tune version update
**PR:** #3161 | **Last activity:** 2025-04-23T15:30:36Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-01-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3161

remove ray tune version affected the installation using google colab

## #3144: (feat) Release resolVI
**PR:** #3144 | **Last activity:** 2025-04-21T21:01:19Z
**State:** merged | **Author:** @canergen | **Comments:** 53 | **Created:** 2025-01-14 | **Labels:** Still Needs Manual Backport, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3144

**@canergen:** Failing tests due to genomepy.

**@ori-kron-wis on `docs/tutorials/notebooks`:** we should remove this tutorial link commit before the merge to main. it is a very old link.

**@ori-kron-wis on `CHANGELOG.md`:** change to 3144

**@ori-kron-wis on `docs/tutorials/notebooks`:** also not to forget to add tutorial, references, user guide etc'.. here.

**@ori-kron-wis on `src/scvi/external/resolvi/_model.py`:** I think it makes sense to move PyroPredictiveMixin to the _mode/base/_pyromixin

**@ori-kron-wis on `src/scvi/external/resolvi/_model.py`:** Did you meant to cite Lopez18?

**@ori-kron-wis on `src/scvi/external/resolvi/_utils.py`:** weights is not used

**@ori-kron-wis on `src/scvi/external/resolvi/_utils.py`:** mc_sample - no such input to this function

**@ori-kron-wis on `tests/external/resolvi/test_resolvi.py`:** I think we will also want to have a load/save unit test for pyro based resolvi, in the same principle of test_lda_model_save_load

**@ori-kron-wis on `src/scvi/external/resolvi/_model.py`:** dont we want a special _validate_anndata for resolvi , just like totalvi has something of its own?

**@ori-kron-wis on `src/scvi/external/resolvi/_utils.py`:** redundant

**@ori-kron-wis on `src/scvi/external/resolvi/_model.py`:** missing from docstring

**@ori-kron-wis on `src/scvi/external/resolvi/_model.py`:** not exists

**@ori-kron-wis on `src/scvi/external/resolvi/_model.py`:** missing %(param_adata)s from docstring

**@ori-kron-wis on `src/scvi/external/resolvi/_model.py`:** missing from docstring

**@ori-kron-wis on `src/scvi/external/resolvi/_model.py`:** missing from docstring

**@ori-kron-wis on `src/scvi/external/resolvi/_module.py`:** what is this input?. its repeated for all functions...

**@ori-kron-wis on `src/scvi/external/resolvi/_module.py`:** this function is deprecated and its probably a legacy.
we mentioned one_hot to be removed from scvi tools v1.3 and suggest to replace it with the `one_hot` function in PyTorch instead

**@ori-kron-wis on `src/scvi/external/resolvi/_module.py`:** dont see it being used

**@ori-kron-wis on `src/scvi/external/resolvi/_module.py`:** n_hidden_encoder?

**@ori-kron-wis on `src/scvi/external/resolvi/_module.py`:** please go over this class docstring, there are many discrepancies

**@ori-kron-wis on `src/scvi/external/resolvi/_module.py`:** one-hot deprecated issue again

**@ori-kron-wis on `src/scvi/external/resolvi/_module.py`:** x_n,y, library are not used. Are they needed for pyro backend? Im not sure

**@ori-kron-wis on `src/scvi/external/resolvi/_module.py`:** also need to go over docstring

**@ori-kron-wis on `src/scvi/module/base/_base_module.py`:** are we generally sure this desing of adding **kwargs to all base modules is something that we need?
this was developed a while back, do we still need this for pyro?

**@ori-kron-wis on `src/scvi/model/base/_pyromixin.py`:** general comment: we need to make sure decipher and amorizedlda didnt get affected from those pyro mixin changes. From what I see they didnt, but we need to keep this in mind

**@ori-kron-wis on `src/scvi/model/base/_archesmixin.py`:** general remark: I would be careful in merging old stuff back after they were already removed (resolvi was developed a while back). need to keep in mind

**@ori-kron-wis on `src/scvi/model/base/_archesmixin.py`:** are we sure we wont get affected in other models? many use this part...

**@ori-kron-wis on `src/scvi/model/base/_differential.py`:** It make sense that if we are pleased with this, merge the DE branch first, then update this branch (safer to do smaller merges to main)

**@ori-kron-wis on `src/scvi/model/base/_archesmixin.py`:** im less familiar with pyro code

**@canergen on `src/scvi/external/resolvi/_model.py`:** Fixed can you check our DE calls and add more arguments to de_dsp.

**@canergen on `src/scvi/external/resolvi/_module.py`:** Removed it. See scvi for it. It's the default in all our models.

**@canergen on `src/scvi/external/resolvi/_module.py`:** Yes you always have to have the same set of inputs (with name)

**@canergen on `src/scvi/external/resolvi/_module.py`:** dispersion is used throughout the function

**@canergen on `src/scvi/external/resolvi/_module.py`:** Dropout rate removed. Sorry for the confusion.

**@canergen on `src/scvi/model/base/_archesmixin.py`:** The old code is a special part. This is a more flexible Arches function (if people use additional n_batch dimensions.

**@canergen on `src/scvi/model/base/_archesmixin.py`:** Essentially pyro manages it's own parameters. Loading torch parameters does not guarantee that the model behaves the same. One could write a model that only relies on torch but with major downsides. Loading a model requires loading the param_store.

**@canergen on `src/scvi/model/base/_differential.py`:** Good with me.

**@canergen on `src/scvi/model/base/_pyromixin.py`:** I'm still not sure about Cell2location and other models that use scvi-tools. We should merge it and have a release candidate. Maybe ping Vitalii about it, who wrote most of the pyro code and is the author of Cell2location.

**@canergen on `src/scvi/model/base/_pyromixin.py`:** Large parts of the code come from him though (but were not merged and he didn't respond to requests to amend).

**@canergen on `src/scvi/module/base/_base_module.py`:** on_load now needs pyro_param_store. The models were never loading correctly.

**@canergen on `src/scvi/module/base/_base_module.py`:** To make it consistent it needs kwargs.

**@canergen on `src/scvi/external/resolvi/_model.py`:** Not sure about it. Can you explain more about the benefits?

**@canergen on `src/scvi/model/base/_archesmixin.py`:** Can you help identify these locations? This would be unwanted side effects.

**@canergen on `src/scvi/external/resolvi/_model.py`:** It's very ResolVI specific function. We can call it ResolVIPredictiveMixin now.

**@canergen on `docs/tutorials/notebooks`:** Can you elaborate etc?

**@ori-kron-wis on `docs/tutorials/notebooks`:** I added the required things for the tutorial to be linked correctly to RTD mainly. also references/ cites, but need to be validated

**@ori-kron-wis on `src/scvi/external/resolvi/_model.py`:** its not a different structure, but maybe we will want to validate that we actually have what it takes to setup the object with this adata, namely having the spatial data and/or coordinates as part of the check, and if spatial data missing issue an error.

on other hand, other spatial models don't have it (but they inherit the base model class)
its just a suggestion.

**@ori-kron-wis on `src/scvi/external/resolvi/_model.py`:** done

**@ori-kron-wis on `src/scvi/model/base/_pyromixin.py`:** will keep this in mind

**@ori-kron-wis on `src/scvi/model/base/_archesmixin.py`:** yeah thats a hard one.
I went over _archesmixin, looks ok .
for pyromixin, perhaps you can have another look.

**@ori-kron-wis on `src/scvi/model/base/_differential.py`:** yes except that we added now more stuff to DE docstring.
Lets keep this in mind (in such case the other branches will be update from this addition)

**@ori-kron-wis on `src/scvi/model/base/_archesmixin.py`:** good. so a load/save test is essential.

## #2931: feat(train) Add support for torch.compile (EXPERIMENTAL)
**PR:** #2931 | **Last activity:** 2025-04-16T13:00:24Z
**State:** closed | **Author:** @canergen | **Comments:** 4 | **Created:** 2024-08-07 | **Labels:** cuda tests, cuda optional tests | **URL:** https://github.com/scverse/scvi-tools/pull/2931

**@canergen:** @ori-kron-wis Can you add tests for all pytorch models (not pyro and not jax) for compile. Can you check speed improvements on your end? You should execute it with: `model.train(accelerator='cuda', plan_kwargs={'n_epochs_kl_warmup': 100, 'compile': True}, datasplitter_kwargs={'drop_last': True})`

**@canergen:** Needs tests like: `model2.train(accelerator='cuda', batch_size=5000, max_epochs=100, train_size=0.9, plan_kwargs={'n_epochs_kl_warmup': 100, 'compile': True}, datasplitter_kwargs={'drop_last': True})` and then get_elbo, get_reconstruction_loss, get_latent.

**@ori-kron-wis:** I added torch compile tests for most models (of course not working with the github action due to that error) - on new servers, it worked fine and was faster, although the compile part will add some overhead.

Currently pyro test not working on a multi GPU machine. Need to see why (only test_pyro_bayesian_regression). once we remove it everything works (it should be passed here)

**@ori-kron-wis:** This branch, not included its tests, is merged to main together with MPS fix in : https://github.com/scverse/scvi-tools/pull/3100

## #3152: docs: update totlavi tutorial with additional pre filtering information
**PR:** #3152 | **Last activity:** 2025-04-15T13:30:42Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-01-15 | **URL:** https://github.com/scverse/scvi-tools/pull/3152

## #3150: test: fix the genomepy bug
**PR:** #3150 | **Last activity:** 2025-04-14T14:31:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-01-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3150

will fix the test that failing  since last updates

close https://github.com/scverse/scvi-tools/issues/3136
close https://github.com/scverse/scvi-tools/issues/3135

## #3132: feat: Improve speed for transfer fields if using many categories.
**PR:** #3132 | **Last activity:** 2025-04-12T11:30:06Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2025-01-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3132

## #3133: fix Load pyro models correctly with restoring param_store
**PR:** #3133 | **Last activity:** 2025-04-10T22:30:47Z
**State:** closed | **Author:** @canergen | **Comments:** 0 | **Created:** 2025-01-10 | **URL:** https://github.com/scverse/scvi-tools/pull/3133

## #3130: ci: Manual Backport of PR 3128 to 1.2.x
**PR:** #3130 | **Last activity:** 2025-04-08T08:00:45Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-01-08 | **URL:** https://github.com/scverse/scvi-tools/pull/3130

pop get bug fix data splitter backport 1.2.x

## #3118: build: move pooch to dependencies decorator
**PR:** #3118 | **Last activity:** 2025-04-01T07:30:08Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-01-01 | **Labels:** internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3118

## #3116: ci: manual backport MPS fix for 1.2.x before release
**PR:** #3116 | **Last activity:** 2025-03-31T09:00:32Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-31 | **URL:** https://github.com/scverse/scvi-tools/pull/3116

## #3100: feat: Support MPS during training and inference
**PR:** #3100 | **Last activity:** 2025-03-31T08:00:07Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 5 | **Created:** 2024-12-17 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3100

add support for Mac GPU (m1,m2,m3) for scvi and revert it to be default option when running from Mac (if available)

Testing are done manually on my MAC (has m3) + verification that still works on CPU/CUDA here

References:
https://github.com/pytorch/pytorch/issues/132605
https://github.com/pytorch/pytorch/issues/77764
https://discourse.scverse.org/t/macbook-m1-m2-mps-acceleration-with-scvi/2075/7

**@ori-kron-wis:** A comparison for training CPU, MPS M3 AND NVidia RTX 6000 Ada 48GB GDDR6
<img width="1160" alt="image" src="https://github.com/user-attachments/assets/8a433309-bdb4-4926-af9f-68a475e9b4a7" />

**@canergen:** The difference was much bigger in my hands when increasing batch size (larger batch size creates larger matrix multiplications where MPS is more efficient than CPU) and compilation. It was actually faster than an A100 on Google Colab then. We should optimize this a bit.

**@canergen on `src/scvi/data/_preprocessing.py`:** We could also do it for other devices. Float32 is sufficient for all computations.

**@canergen on `tests/model/test_destvi.py`:** Remove this.

**@canergen (review, approved):** See two minor comments. One tensor should be float32 independent of MPS second printing during test. Add warning that MPS can be enabled now. Afterwards merge.

## #3115: ci: manual backport scvi hub 1.2.x
**PR:** #3115 | **Last activity:** 2025-03-24T22:30:10Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-24 | **URL:** https://github.com/scverse/scvi-tools/pull/3115

Re: [scverse/scvi-tools] feat: Change template for HuggingFace. (PR #3078)

## #3110: bug: CUDA fix in decipher
**PR:** #3110 | **Last activity:** 2025-03-24T22:00:22Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 4 | **Created:** 2024-12-23 | **Labels:** Still Needs Manual Backport, cuda tests, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3110

@justjhong  I already fixed one of the tests (but you should review it)

close https://github.com/scverse/scvi-tools/issues/3109

**@justjhong (review, approved):** Sorry about this and thanks for squashing the bug! Is the other test fixed as well or should I take a stab at it?

**@canergen:** Hi, I don't think so the test reports where off here, so I restarted them. It's pretty much the same thing with device handling.

**@ori-kron-wis:** @justjhong no the other test is failing, I wasnt sure what will be the way to go, please see if you can fix it.
yes it is basically on device handling (cpu and gpu calculation at the same time, but in the trajectory part, which is all cpu)

**@justjhong:** @ori-kron-wis @canergen remaining test should be fixed now

## #3078: feat: Change template for HuggingFace.
**PR:** #3078 | **Last activity:** 2025-03-24T20:00:19Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-12-04 | **Labels:** hub, cuda tests, private tests | **URL:** https://github.com/scverse/scvi-tools/pull/3078

## #3111: test: Fix slow tests
**PR:** #3111 | **Last activity:** 2025-03-23T18:00:25Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-23 | **URL:** https://github.com/scverse/scvi-tools/pull/3111

make several tests run faster by using smaller data or putting them under optional.
It reduces 8 minutes from the default test which now takes just 3 min on local device

## #2379: Can hub paper
**PR:** #2379 | **Last activity:** 2025-03-23T05:00:07Z
**State:** closed | **Author:** @canergen | **Comments:** 8 | **Created:** 2024-01-05 | **Labels:** P0 | **URL:** https://github.com/scverse/scvi-tools/pull/2379

Adds minified mode to CondSCVI. Simplifies minification for new models. Adds add_latent_posterior mode which keeps count data. Fixes glitches in DE function.
-   [X] Tests added and passed if fixing a bug or adding a new feature
-   [X] All code checks passed
-   [X] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature

**@martinkim0:** If possible, could you separate this out into 4 PRs:

- Minified mode for CondSCVI
- Simplification of minification for new models
- `add_latent_posterior` mode
- Fixes in differential expression

Thanks

**@martinkim0 on `scvi/model/base/_base_model.py`:** From my understanding, the only difference between `"latent_posterior_parameters"` and `"add_posterior_parameters"` is that the count data is preserved in the latter.

I'm thinking it might be less confusing for the end user if, instead of specifying a `minified_data_type`, we can directly let them pass in `keep_count_data` to distinguish between these two modes. What do you think?

**@martinkim0 on `scvi/model/base/_base_model.py`:** What's the reason this part uses `__contains__` instead of a `minified_data_type in ADATA_MINIFY_TYPE`? I think the latter is more readable and should work with the `NamedTuple`.

**@martinkim0 on `scvi/model/base/_base_model.py`:** If the plan is to put this method under `BaseModelClass`, we should also move over the other methods under `BaseMinifiedModeModelClass` and then delete it. What do you think?

**@martinkim0 on `scvi/model/utils/_minification.py`:** Thoughts on checking whether `adata.X` is a sparse matrix and if not, sparsify it (in the spirit of minification)?

**@martinkim0 on `scvi/model/utils/_minification.py`:** It may also make sense to only copy the count layer registered with the manager so we don't have to carry around the unused layers as part of the minified data.

**@martinkim0 (review, commented):** Thanks, LGTM overall! Just one major comment about switching the new minified mode to a new argument and some minor comments about performance/storage.

Since there's a lot of conflicts w/ the main branch, I can take care of transferring this to another PR and tagging you as co-author.

**@canergen on `scvi/model/base/_base_model.py`:** Sounds good. Will be cleaner. Inititally the idea was to have more modes. However, I can't imagine a different mode.

## #3108: ci: backport: numpy2 branch 1.2.x manual backport
**PR:** #3108 | **Last activity:** 2025-03-22T22:30:06Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-22 | **URL:** https://github.com/scverse/scvi-tools/pull/3108

## #2735: Poissonmultivi
**PR:** #2735 | **Last activity:** 2025-03-22T19:30:16Z
**State:** closed | **Author:** @lauradmartens | **Comments:** 3 | **Created:** 2024-04-18 | **Labels:** P2 | **URL:** https://github.com/scverse/scvi-tools/pull/2735

Hi @martinkim0,

I had some time and added the Poisson loss also to the MultiVI model (POISSONMULTIVI) to the external models.

Addresses #2257 for Poisson likelihood.

**@lauradmartens:** I added the option to have separate size factors for RNA and ATAC, not sure if this is the best way.

**@canergen:** Quick check looks good. Can you explain, why we don't inherit from MULTIVI and MULTIVAE?

**@canergen:** Closing here due to inactivity. We have our own proposed Poisson distribution in multiVI that will be merged in the near future.

## #3091: Add Decipher post-training methods
**PR:** #3091 | **Last activity:** 2025-03-22T19:30:13Z
**State:** merged | **Author:** @justjhong | **Comments:** 2 | **Created:** 2024-12-13 | **Labels:** Still Needs Manual Backport, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3091

Adds the following downstream methods to the Decipher class.
- `rotate_decipher_components`
- `compute_imputed_gene_expression`
- `compute_decipher_time`
- `compute_gene_patterns`
- All trajectory related methods

This is the remaining functionality desired to transfer from the original implementation.
Note, this implementation takes a more scvi-tools-esque approach to each of the methods,
avoiding saving results to the anndata object directly.

cc @ANazaret

**@canergen:** LGTM. Please merge other PR into this one and this one into main.

**@justjhong:** @canergen addressed the comments!

## #2842: feat: support numpy 2.0
**PR:** #2842 | **Last activity:** 2025-03-22T19:00:12Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 8 | **Created:** 2024-06-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2842

closes #2390

**@martinkim0:** this is currently blocked by the following upstream dependencies not supporting numpy 2.0:
- loompy
- pymde

**@Zethson:** The last release of pymde was in 2022 and the last commit a year ago. I am not sure how sustainable it is to keep depending on it...

**@canergen:** Agreed seems like lowly maintained. I am then also against keeping it optional and we should just highlight it in some tutorial. With RAPIDS UMAP the need is also much smaller now. Loompy still doesn't support >2.0 based on a quick check though. So let's wait until they have figured things out and drop pyMDE then.

**@canergen:** @ori-kron-wis Can you switch loom to anndata.io (https://anndata.readthedocs.io/en/latest/generated/anndata.io.read_loom.html)? I assume we then support numpy>2.0. We should for now make pyMDE optional and set an optional requirement to numpy<2.0 for this dependency. We should drop it for the 1.3 release.

**@ori-kron-wis:** @canergen
the issue is with numpy>2.0 + loompy.connect, which is barely maintained.

At anndata at one hand does not have a numpy upper limit constraint, and at the other has its own read_loom function that uses the same loompy.connect under the hood. Tried to use that and got the same error as above, @ilan-gold can confirm he sees that error in his tests.

Therefore, unless loompy will solve it (see https://github.com/linnarsson-lab/loompy/issues/186), I dont think theres much we can do but to issue warnings for the next release + to have it optional in tests, like census. See my commits.

As I mentioned,  cellxgene census package, which now uses tiledbsoma is also pinned for numpy<2.0

GimVI which is the only model uses loom should state it needs numpy<2.0 in its tutorial. …

**@canergen:** I assume loompy is a tutorial dependency? Let's get rid of loompy. I set up dvc yesterday with gdrive backend. We could switch all our tutorials to use our own files and store them as h5ad preprocessed. It will make us less dependent on some internet resources.
We don't need pyMDE anymore (I would argue rapids UMAP is good) and it's not well maintained. It's also quite inconsistent as it's utils code.
For cellXgene-census, we should raise an issue there.

**@ori-kron-wis:** I updated this branch and all loompy related things are gone.
Right now adata files are stored in figshare. As a 2nd step we might check the gdrive dvc , which Im still figuring out.
Also, those loompy tests took time , so now they are all under the --internet flag.

**@ori-kron-wis:** Pymde was removed from tutorials as well (see https://github.com/scverse/scvi-tutorials/pull/378)

## #3092: Add Decipher Trajectory methods
**PR:** #3092 | **Last activity:** 2025-03-21T04:00:09Z
**State:** merged | **Author:** @justjhong | **Comments:** 4 | **Created:** 2024-12-13 | **URL:** https://github.com/scverse/scvi-tools/pull/3092

Implements the methods that require a pre-computed trajectory onto the Decipher model class.

cc @ANazaret

**@canergen on `src/scvi/external/decipher/_model.py`:** We don't have a dependency of sklearn? Please use lazy import.

**@canergen on `src/scvi/external/decipher/utils/__init__.py`:** Im confused about the rotate file? It doesn't exist right?

**@canergen:** LGTM. See two point above, fix pre-commit missing empty line and add CHANGELOG.

**@justjhong on `src/scvi/external/decipher/utils/__init__.py`:** it exists within the utils folder

## #3095: fix: Explicity use weights_only=False in torch.load functions
**PR:** #3095 | **Last activity:** 2025-03-16T09:30:08Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2024-12-16 | **URL:** https://github.com/scverse/scvi-tools/pull/3095

Added weights_only=False for torch load functions for future proof of error message from torch

close https://github.com/scverse/scvi-tools/issues/3093

**@canergen (review, approved):** LGTM

## #3090: ci: Remove daily run of multiGPU test
**PR:** #3090 | **Last activity:** 2025-03-12T12:30:28Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3090

## #2982: test: Fix hugging face create repo test which was failing
**PR:** #2982 | **Last activity:** 2025-03-12T07:12:41Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2024-09-19 | **Labels:** private tests | **URL:** https://github.com/scverse/scvi-tools/pull/2982

Added a check on whether repo exists before creating it, which failed …previous test

**@canergen on `tests/hub/test_hub_model.py`:** We should do it repo_exists delete_repo and then execute the real test.

## #3036: fix(train): in case of last batch <=2, move to validation if possible
**PR:** #3036 | **Last activity:** 2025-03-12T07:11:45Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 31 | **Created:** 2024-10-31 | **URL:** https://github.com/scverse/scvi-tools/pull/3036

In case that train_size is None and the size of the last batch during training is <=2 , we adaptively move those samples from training to validation if possible. If train_size is set by user we do no fix this error and let the user change its train_size, selected indices or use drop last batch option.
close https://github.com/scverse/scvi-tools/issues/3035

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** No need to. If the user provides indices it should just break.

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** .get is preferable over pop as it keeps the dictionary unchanged.

**@canergen on `tests/model/test_scvi.py`:** train_size=1.0 should lead to exactly this train size. There needs to be an option to fix train_size. None could lead to train_size 0.9 if possible and otherwise adjust it.

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** yeah, for some reason get didnt work here

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** I.e. 0.9 and potentially adding small last batch to validation cells

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** explicit (train_size is None)

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** Do we need this if drop_last is true?

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** I'm not sure how drop_last is handled now?

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** The warning should still be there.

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** typo and I think the comment is not very clear.

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** Warning should still be printed, if train size is not None.

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** Best case you change the prodecure here. Keep batch_size and add another argument, adapt_train_size to highlight this use case.

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** Change documentation as above.

**@canergen on `src/scvi/external/contrastivevi/_contrastive_data_splitting.py`:** Are we sure that the pop is ok and it still uses the correct batch size afterward?

**@ori-kron-wis on `src/scvi/external/contrastivevi/_contrastive_data_splitting.py`:** pop is what we have now in the main branch. tests are ok.

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** so warning yes, but with no adaptive moving of cells

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** I reverted the current logic. check again

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** This one if confusing if drop_last it will drop the last batch no matter how many cells it contains.

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** to avoid error during training. Set train_size to a fixed size to avoid this.

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** this one is wrong

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** this one to

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** it is 0.9 if given as None during init.
but as we discussed, we adapt the last batch only if it was in fact None, this is why we have the flag train_size_is_none

did you mean something else?

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** True. this part is not about the drop_last logic.

this part of code is about when to show the warning. and a warning will be shown if we do have 1-2 cells in last batch but also when user didnt select drop_last with cell==1. whoever did it, doesnt need to see this warning, because it will not fail for him

only if also train_size_is_none there will be adaptive cell transferring to the validation set, if exists

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** whats wrong?

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** Again the check doesn't need to be num_of_cells == 1 and drop_last is True. It should be: (num_of_cells < 3 and num_of_cells > 0) and drop_last is False

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** I think we want a message how to avound moving cells from training to validation. The user avoids it when stating train_size=0.9

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** This is confusing. See comment above - line 179 should be gone.

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** ok

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** ok

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** yes

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** Update drop_last here.

## #3128: bug: Batch Size is not utilised properly with the use of external indices following last batch fix.
**PR:** #3128 | **Last activity:** 2025-03-12T07:10:33Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-01-07 | **URL:** https://github.com/scverse/scvi-tools/pull/3128

close https://github.com/scverse/scvi-tools/issues/3123

continuing: https://github.com/scverse/scvi-tools/pull/3036

## #3147: docs: update RTD for docker links
**PR:** #3147 | **Last activity:** 2025-03-12T07:10:24Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-01-14 | **URL:** https://github.com/scverse/scvi-tools/pull/3147

close https://github.com/scverse/scvi-tools/issues/3131

## #3085: misc: Address AnnData >= 0.11 deprecation warnings
**PR:** #3085 | **Last activity:** 2025-03-11T19:00:42Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 5 | **Created:** 2024-12-09 | **URL:** https://github.com/scverse/scvi-tools/pull/3085

close https://github.com/scverse/scvi-tools/issues/3083

**@canergen on `src/scvi/data/__init__.py`:** This one requires anndata>0.11

**@canergen on `src/scvi/data/_anntorchdataset.py`:** This one breaks code for anndata 0.10

**@canergen on `src/scvi/data/_anntorchdataset.py`:** Here is legacy code. That we should remove

**@canergen on `src/scvi/data/_anntorchdataset.py`:** This one breaks code for anndata 0.10

**@canergen (review, approved):** Remove the anndata legacy ImportError blocks.

## #3082: ci: Add optional and internet tests
**PR:** #3082 | **Last activity:** 2025-03-09T09:30:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-08 | **Labels:** cuda tests, private tests, optional tests, internet tests | **URL:** https://github.com/scverse/scvi-tools/pull/3082

Updated the scvi-tools tests schemes

## #3079: (fix) make history indices categorical before saving for compatibility with pandas
**PR:** #3079 | **Last activity:** 2025-03-05T18:00:57Z
**State:** closed | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-12-05 | **URL:** https://github.com/scverse/scvi-tools/pull/3079

…versions.

## #3081: build: backport from pr3080 Fix changelog and update cuda dependecy list
**PR:** #3081 | **Last activity:** 2025-03-05T12:00:24Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-05 | **URL:** https://github.com/scverse/scvi-tools/pull/3081

manual backport from main

## #3080: build: Fix changelog and update cuda dependecy list
**PR:** #3080 | **Last activity:** 2025-03-05T11:30:13Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-05 | **Labels:** releases | **URL:** https://github.com/scverse/scvi-tools/pull/3080

Updated the log for new release

## #3061: feat: Support for minification in totalVI
**PR:** #3061 | **Last activity:** 2025-03-04T19:00:16Z
**State:** merged | **Author:** @canergen | **Comments:** 12 | **Created:** 2024-11-30 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3061

Add support of minification in totalVI

**@ori-kron-wis on `eval-multivi/output.png`:** do we need this into the main repo top-level hierarchy?

**@ori-kron-wis on `src/scvi/model/_totalvi.py`:** didnt we want to have a warning for setup_anndata: "TOTALVI is supposed to work with MuData"

**@ori-kron-wis on `src/scvi/model/_scanvi.py`:** Why do we also need use_minified? isnt it just the opposite of (adata_minify_type not None). if so , why not also in scvi?

**@ori-kron-wis on `src/scvi/model/_totalvi.py`:** maybe better to change docstring adata to be Ann or Mu Data

**@ori-kron-wis on `src/scvi/model/_totalvi.py`:** is it used somewhere?

**@ori-kron-wis on `src/scvi/model/base/_base_model.py`:** We previously had it as an abstract methods/class. Will this implementation always work for our different models?

**@ori-kron-wis on `src/scvi/model/utils/_minification.py`:** I understand now we dont create a copy of the mdata object, is there a place to update the tutorial(s)? or add a part for the totalvi minification?

**@ori-kron-wis on `src/scvi/module/_totalvae.py`:** why?

**@canergen on `src/scvi/model/_scanvi.py`:** There is no field scanvi_latent_qzm when making a scVI model with counts and latent parameters a scanvi model. It fails if these fields don’t exist, that’s why I added the use_minified option

**@canergen on `src/scvi/model/base/_base_model.py`:** That was the change in simplifying minifying. If we inherit from this method than it is supported.

**@canergen on `src/scvi/model/utils/_minification.py`:** I don't get this one? It's still creating a copy.

**@canergen on `src/scvi/module/_totalvae.py`:** It's not used. Not storing it is more efficient.

## #3075: Docs: Update YosefLab link
**PR:** #3075 | **Last activity:** 2025-03-04T14:01:35Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3075

update yoselflab in docs

## #3071: docs: Update methylvi tutorial link
**PR:** #3071 | **Last activity:** 2025-03-04T11:00:26Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2024-12-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3071

@ethanweinberger

**@ethanweinberger:** 🚀

## #3070: release: backport Updates for scvi-tools v1.2.1
**PR:** #3070 | **Last activity:** 2025-03-04T10:00:26Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-04 | **Labels:** releases | **URL:** https://github.com/scverse/scvi-tools/pull/3070

## #3069: release: Updates for scvi-tools v1.2.1
**PR:** #3069 | **Last activity:** 2025-03-04T09:30:25Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-04 | **URL:** https://github.com/scverse/scvi-tools/pull/3069

## #3062: bug: Fix bad tutorial link
**PR:** #3062 | **Last activity:** 2025-03-01T08:00:07Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-12-01 | **URL:** https://github.com/scverse/scvi-tools/pull/3062

Remove bad tutorial link which was a legacy merge during the merge of https://github.com/scverse/scvi-tools/commit/7c96323e9b1191a95ae0a8e1ba0216af1a2dd732

## #2883: refactor(model): refactor out common minified mode methods
**PR:** #2883 | **Last activity:** 2025-02-27T07:30:16Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 4 | **Created:** 2024-07-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2883

**@canergen on `src/scvi/model/base/_base_model.py`:** Why do we need this? Was it creating issues otherwise?

**@canergen:** @martinkim0 Was this one ready to merge or are things missing?

**@canergen on `src/scvi/model/utils/_minification.py`:** Change back to keep all layers

**@canergen on `tests/model/test_models_with_minified_data.py`:** Those two lines should be removed.

## #3058: fix: gimVI mini batch append on CPU first
**PR:** #3058 | **Last activity:** 2025-02-27T07:00:14Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-11-28 | **Labels:** gimvi | **URL:** https://github.com/scverse/scvi-tools/pull/3058

Fixing gimVI get_latent and get_imputed to append mini batches into CPU first (and not to GPU first) in order to save GPU memory, as was done in VAE.

close https://github.com/scverse/scvi-tools/issues/3057

## #3056: feat: METHYLVI to scvi-tools 1.2.x
**PR:** #3056 | **Last activity:** 2025-02-26T04:00:33Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-11-27 | **URL:** https://github.com/scverse/scvi-tools/pull/3056

METHYLVI manual merge into v1.2.x due to backporting failure
It now can be released with scvi-tools 1.2.1 + (tutorial is also merged)

@ethanweinberger

## #3051: feat: METHYLVI retrieve normalized methylation levels for specific context
**PR:** #3051 | **Last activity:** 2025-02-25T07:00:26Z
**State:** merged | **Author:** @ethanweinberger | **Comments:** 0 | **Created:** 2024-11-21 | **URL:** https://github.com/scverse/scvi-tools/pull/3051

@canergen per your email, I added a flag to `METHYLVI`'s `get_normalized_methylation` function that retrieves methylation levels for the specified context.

## #3044: feat: Add variance to ZINB model
**PR:** #3044 | **Last activity:** 2025-02-18T10:00:12Z
**State:** merged | **Author:** @rvinas | **Comments:** 3 | **Created:** 2024-11-15 | **URL:** https://github.com/scverse/scvi-tools/pull/3044

Implemented variance of ZINB distribution

**@canergen:** Thanks. Very appreciated. Do you have any link or math to clarify the computation?

**@canergen:** @ori-kron-wis I checked it an it's correct. Can you add a release note and merge it after the minified PR.

**@rvinas:** > Thanks. Very appreciated. Do you have any link or math to clarify the computation?

@canergen @ori-kron-wis Apologies for the delay and thank you for accepting my pull request!

I used the following NB parameterization:

$$
f_{NB}(x; r, p) = \frac{(x+r-1)!}{x!(r-1)!} (1-p)^x p^r
$$

The ZINB PMF is:

$$
f_{ZINB}(x; r, p, \pi) = (x == 0)\big(\pi + (1 - \pi) f_{NB}(x; r, p)\big) + (x > 0) (1 - \pi) f_{NB}(x; r, p)
$$

---
To calculate the ZINB variance, I wrote $V[x]$ as follows

$$
V[x] = E[x²] - E[x]² = E[x(x-1)] + E[x] - E[x]²
$$

and then computed $E[x]$ (the mean) and $E[x(x-1)]$.

---

First, here is how to calculate the mean $E[x]$ of a ZINB:

$$
\begin{align*}
E[x] &= \sum_{x=0}^{\infty} x \cdot f_{ZINB}(x; r, p, \pi) \\
&= (1 - \pi) \sum_{x=1}^{\ …

## #3192: feat: scib-autotune
**PR:** #3192 | **Last activity:** 2025-02-18T07:56:45Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-02-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3192

replacing https://github.com/scverse/scvi-tools/pull/3168

## #3045: feat(external): adding batch_key and labels_key
**PR:** #3045 | **Last activity:** 2025-02-17T10:00:10Z
**State:** merged | **Author:** @mys721tx | **Comments:** 5 | **Created:** 2024-11-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3045

Adds batch_key and labels_key per documentation. Also corrected the reference to scvi.external.

**@canergen (review, changes requested):** Thanks for the contribution. LGTM. Please add a release note and a test for both fields.

**@mys721tx (review, commented):** @canergen Let me know if the test case is good enough. I haven't find an example for the labels_key in the existing codes.

**@canergen on `tests/external/scar/test_scar.py`:** Please add label_key="batch". It's good to verify that handling label_key is not broken in the future.

**@mys721tx on `tests/external/scar/test_scar.py`:** Looks like some other test cases the renaming is not strictly necessary. Should we keep that?

**@mys721tx (review, commented):** Both `batch_key` and `labels_key` are added to the test case.

## #3015: feat: implement Decipher model in external
**PR:** #3015 | **Last activity:** 2025-02-11T22:30:21Z
**State:** merged | **Author:** @justjhong | **Comments:** 44 | **Created:** 2024-10-15 | **Labels:** cuda tests, on-merge: backport to 1.3.x | **URL:** https://github.com/scverse/scvi-tools/pull/3015

CC @ANazaret

Implements Decipher model (https://github.com/azizilab/decipher, https://www.biorxiv.org/content/10.1101/2023.11.11.566719v1) into external/

For now, it only includes base implementation without many of the downstream workflows from the original implementation.
Includes minor non-breaking changes to the `LowLevelPyroTrainingPlan`.

Test: was able to approximately reproduce figures from the tutorial (https://github.com/azizilab/decipher/blob/main/examples/1-tutorial.ipynb), some of the v plots for several random seeds below:

Original implementation:
![decipher_orig_0](https://github.com/user-attachments/assets/9e3e45ff-b5dd-48fc-bbbf-f98bd2751ea4)
![decipher_orig_1030](https://github.com/user-attachments/assets/2e035c43-8f1a-4d2c-bf33-9ae4d660e7b2)

New implementation:
![decipher_tutorial_scvi_0](https://github.com/user-attachments/assets/c13a1ec9-133e-414f-8c79-cc7304ff99e6)
![decipher_tutorial_scvi_1](https://github.com/user-attachments/assets/30908122-928f-4275-a05e-20624782c006)
![decipher_tutorial_scvi_2](https://github.com/user-attachments/assets/ecaa7d3c-2ec2-4975-8da2-656eb2027342)
![decipher_tutorial_scvi_3](https://github.com/user-attachments/assets/e5ebb920-ff43-472f-b3b1-0ccbb843b24d)

**@justjhong:** Not sure why the cuda tests are failing on import of the Decipher class. Any ideas? @canergen @ori-kron-wis

**@ori-kron-wis:** @justjhong  I updated the main branch with the updated cuda test file we need now to run on WIS servers and merged this PR with it. Now the tests work.
However, test_decipher is failing. Not sure why, I can only say it is passing in a non-CUDA environment, and failing in both single and multi GPU environments. Can it be related to the fact that it is Pyro based?

**@justjhong:** @ori-kron-wis thanks for your help confirming its a real bug. I will debug this on my local CUDA machine and update the PR accordingly

**@justjhong:** @ori-kron-wis I implemented the fix which passes local CUDA tests, but receiving this import error once again. How were you able to bypass this error the previous time? Otherwise, I've prepped the PR with the corresponding release note and docs for the next release. Thank you!

**@ori-kron-wis:** you are right, it wasn't solved.
I cleared the runner cache locally on the server + restarted it and now it looks ok again. one of those voodoo things ;-)

**@justjhong:** @ori-kron-wis Haha these flaky things are never satisfying but thank you for finding the fix! I will add decipher to the docs first before asking you for the final review.

Aside: do you think there should be a simple PR checklist for the standard things for typical contributions? I keep forgetting things (e.g., CHANGELOG, function level documentation, add classes to docs if necessary, add backport label if needed before merge)

**@justjhong:** @ori-kron-wis once checks pass, this PR should be ready for review and merge 👍

**@justjhong:** @ori-kron-wis cuda tests failing after merging with main. do you mind taking a look before the pr gets out of date again?

**@ori-kron-wis:** @justjhong yeah , had to do major updates on the servers. hope that it will be fine now.

**@justjhong:** Thanks @ori-kron-wis ! if everything looks can you approve the PR? @canergen

**@justjhong:** @ori-kron-wis @canergen bump on this PR

**@canergen on `.github/workflows/test_linux_cuda.yml`:** What's this?

**@canergen on `src/scvi/external/decipher/_components.py`:** Can you explain?

**@canergen on `src/scvi/external/decipher/_components.py`:** Please call it self.activation_fn

**@canergen on `src/scvi/external/decipher/_components.py`:** Comment this line.

**@canergen on `src/scvi/external/decipher/_model.py`:** better word than interpretable?

**@canergen on `src/scvi/external/decipher/_model.py`:** Do you feel strong about this default?

**@canergen on `src/scvi/external/decipher/_model.py`:** This is not a remark to fix but just curiosity.

**@canergen on `src/scvi/external/decipher/_components.py`:** Is there any advantage here from ModuleList over just the list?

**@canergen on `src/scvi/external/decipher/_module.py`:** Can you expand on this?

**@canergen on `src/scvi/external/decipher/_module.py`:** It's likely because you don't have a single parameter?

**@canergen on `src/scvi/external/decipher/_module.py`:** You could set your dummy to be this one.

**@canergen on `src/scvi/external/decipher/_module.py`:** No warm up?

**@canergen on `src/scvi/external/decipher/_module.py`:** why not make beta an optional argument to model and guide and overwrite it then. This is cleaner.

**@canergen on `src/scvi/external/decipher/_module.py`:** Why do you need a try block here?

**@canergen on `src/scvi/external/decipher/_trainingplan.py`:** LayerNorm also has this problem? Any literature that does something similar?

**@canergen on `src/scvi/external/decipher/_trainingplan.py`:** Are these missing from LowLevelPyroTrainingPlan? Should we add them there?

**@canergen on `src/scvi/external/decipher/_module.py`:** 2 * [dim_v]

**@canergen on `src/scvi/external/decipher/_module.py`:** Is dim_v fixed or do you use other values than 2?

**@justjhong on `.github/workflows/test_linux_cuda.yml`:** Not sure, I believe @ori-kron-wis made this change while debugging the tests. Could you explain Ori?

**@justjhong on `src/scvi/external/decipher/_components.py`:** this produces slices along the output, which will just be a concatenated version of all outputs needed, so that the output can be separated by the provided input_dims. It's a bit tricky, but I think the comment above serves the purpose

**@justjhong on `src/scvi/external/decipher/_model.py`:** Unfortunately not, since it captures the same info as z, just meant to be more directly interpretable

**@justjhong on `src/scvi/external/decipher/_model.py`:** I believe there were bugs with batch norm when thiswasn't there and the final batch was of size 1

**@justjhong on `src/scvi/external/decipher/_components.py`:** Module list ensures the element parameters are properly registered. If they are just in a list and the modules arent direct parameters of the nn.Module class I think it doesnt get picked up by the optimizer

**@justjhong on `src/scvi/external/decipher/_module.py`:** I think it's a relatively clean way to make automove work for pyro modules. The pyro params don't get stored in the same way as normal torch parameters, which is why auto_move_breaks if there are no actual parameters on the class. We do the same thing for the other pyro modules in the repo (e.g., https://github.com/scverse/scvi-tools/blob/main/src/scvi/module/_amortizedlda.py#L95)

**@justjhong on `src/scvi/external/decipher/_module.py`:** pyro.param doesn't actually create a torch parameter logged in module.parameters()

**@justjhong on `src/scvi/external/decipher/_module.py`:** great idea, implemented this

**@justjhong on `src/scvi/external/decipher/_trainingplan.py`:** not actually sure, this was copied over from original impl, will ask

**@justjhong on `src/scvi/external/decipher/_trainingplan.py`:** these are only in the PyroTrainingPlan, not the LowLevelPyroTrainingPlan. Whether we want to push it back into the low-level class is up to you

**@justjhong on `src/scvi/external/decipher/_module.py`:** It can be changed, but in practice it is always set to 2 for the sake of visualization. I think we can leave it as a hyperparameter here since dim_v > 2 is potentially useful.

**@canergen on `src/scvi/external/decipher/_module.py`:** Please change to [dim_v] * 2 for consistency.

**@ori-kron-wis on `.github/workflows/test_linux_cuda.yml`:** yeah I wanted to see if the cuda test error we had was somehow related to the commit history depth, so I tried it in the branch. But eventually it was about cleaning local caches + updating packages on the linux machine.
I think it only happens once this get done from a forked repo.
we can revert this

**@justjhong on `src/scvi/external/decipher/_module.py`:** this was addressed in the latest commit

**@canergen (review, approved):** Please provide more information on what context means and how to use it in the user guide.

## #3042: docs: fix RTD source links
**PR:** #3042 | **Last activity:** 2025-02-11T12:00:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-11-13 | **URL:** https://github.com/scverse/scvi-tools/pull/3042

## #3030: Update _base_components.py
**PR:** #3030 | **Last activity:** 2025-02-10T20:00:10Z
**State:** merged | **Author:** @canergen | **Comments:** 1 | **Created:** 2024-10-24 | **URL:** https://github.com/scverse/scvi-tools/pull/3030

Add small offset to scale in totalVI decoder

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/3028

## #3170: code to release nicheVI as part of scvi.external
**PR:** #3170 | **Last activity:** 2025-02-02T14:06:48Z
**State:** closed | **Author:** @LevyNat | **Comments:** 0 | **Created:** 2025-02-02 | **URL:** https://github.com/scverse/scvi-tools/pull/3170

- TODO: update docstrings, add tutorial and model documentation.

## #3155: README typos, pyproject lints
**PR:** #3155 | **Last activity:** 2025-01-21T15:25:41Z
**State:** merged | **Author:** @ryan-williams | **Comments:** 0 | **Created:** 2025-01-16 | **URL:** https://github.com/scverse/scvi-tools/pull/3155

## #3024: (ci) (test) Updated CUDA test yaml file
**PR:** #3024 | **Last activity:** 2025-01-18T10:00:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-10-20 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/3024

Updated the CUDA test to be able to run on WIS servers properly

## #3017: Update pyproject.toml for scverse integration tests
**PR:** #3017 | **Last activity:** 2025-01-13T10:00:35Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-10-15 | **URL:** https://github.com/scverse/scvi-tools/pull/3017

needed to had a "test" not "tests" in the pyproject

## #3141: ci: setuptools 75.8.0 bug?
**PR:** #3141 | **Last activity:** 2025-01-12T12:27:21Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-01-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3141

check if the bug in the github runner test test_add_dna_sequence is resulted from the latest setuptools update

## #3137: [feat] Improved pyro sampling for large number of cells
**PR:** #3137 | **Last activity:** 2025-01-12T07:44:23Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2025-01-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3137

## #3139: feat: Change defaults in DE testing to change mode, fix bugs
**PR:** #3139 | **Last activity:** 2025-01-12T07:24:13Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2025-01-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3139

## #3138: [feat] scArches support for pyro based models
**PR:** #3138 | **Last activity:** 2025-01-12T07:11:42Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2025-01-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3138

## #3134: fix: Correct model loading for pyro and pyro Arches support.
**PR:** #3134 | **Last activity:** 2025-01-12T07:10:28Z
**State:** closed | **Author:** @canergen | **Comments:** 0 | **Created:** 2025-01-10 | **URL:** https://github.com/scverse/scvi-tools/pull/3134

## #3126: misc: Fix the batch size warning in case of small last batch when using external indices
**PR:** #3126 | **Last activity:** 2025-01-08T07:03:55Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2025-01-07 | **URL:** https://github.com/scverse/scvi-tools/pull/3126

## #2834: feat(external): implement METHLYVI for scBS-seq data
**PR:** #2834 | **Last activity:** 2025-01-04T10:30:22Z
**State:** merged | **Author:** @ethanweinberger | **Comments:** 67 | **Created:** 2024-06-10 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2834

This PR implements methylation variational inference (methylVI) for modeling methylation data from single-cell bisulfite sequencing (scBS-seq) experiments, described originally in [Weinberger and Lee (2024).](https://openreview.net/forum?id=Mg2DM0F3AY). In short, methylVI assumes that counts of methylated cytosines across pre-defined genomic region features follow a [Beta-Binomial distribution](https://docs.scvi-tools.org/en/latest/api/reference/scvi.distributions.BetaBinomial.html). As a placeholder citation I put in a reference to the workshop paper with the intention of swapping in a citation to the full paper once we upload it to bioRxiv.

All implementation code can be found in `scvi/external/methylvi`. Of note, as part of this PR I've added a new `DecoderMETHYLVI` class in `external/methylvi/_base_components.py` for obtaining decoded Beta-Binomial parameters for BS-seq data. This class may be useful for the development of future models, and might be worth moving out of external. Otherwise, the bulk of the implementation code can be found in `scvi/external/methylvi/_model.py` and `scvi/external/methylvi/_module.py`.

I structured my implementation of methylVI so that the model could be used with a single methylation modality an AnnData object (e.g. CpG gene body features) or multiple modalities in a MuData object (e.g. both CpG and non-CpG gene body features as separate modalities). To avoid repeating too much code, under the hood I tried to treat models trained with …

**@ethanweinberger on `docs/references.bib`:** I put this in as an initial placeholder for the reference. This will be replaced with the full preprint once it's on bioRxiv.

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** This (and a similar line in `setup_anndata`) was a hack so that I could access modality names later when instantiating the class. Is there a smarter way to do this?

**@ethanweinberger on `docs/user_guide/models/methylvi.md`:** As soon as the model is merged into scvi-tools I can add tutorial notebooks from [our original repository](https://github.com/suinleelab/methylVI) to the scvi-tools repo.

**@martinkim0 on `src/scvi/external/methylvi/_model.py`:** Thoughts on changing this to `METHYLVI` for consistency with `METHYLVAE`?

**@martinkim0 on `src/scvi/external/methylvi/_model.py`:** ```suggestion
        AnnData object that has been registered via :meth:`~scvi.external.MethylVI.setup_anndata`.
```

**@martinkim0 on `src/scvi/external/methylvi/_model.py`:** ```suggestion
        Keyword args for :class:`~scvi.external.methylvi.METHYLVAE`
```

**@martinkim0 on `src/scvi/external/methylvi/_model.py`:** ```suggestion
```

**@martinkim0 on `src/scvi/external/methylvi/_model.py`:** Feel free to add a citation here by adding :cite:p:\`Weinberger2023a\`

**@martinkim0 on `src/scvi/model/_scvi.py`:** revert this?

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** Sounds good!

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
```python
```
for syntax highlighting

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
```python
```
for syntax highlighting

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
In {meth}`~scvi.external.MethylVI.get_normalized_methylation` MethylVI returns the expected value of $\mu_i$ under the approximate posterior. For one cell $i$, this can be written as:
```

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
Differential methylation analysis is achieved with {meth}`~scvi.external.MethylVI.differential_methylation`.
```

**@martinkim0 on `CHANGELOG.md`:** ```suggestion
- Add {class}`scvi.external.methylVI` for modeling methylation data
    from single-cell bisulfite sequencing (scBS-seq) experiments {pr}`2834`.
```

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
For each context, methylVI accepts two count matrices as input $Y^{C}_{mc}$ and $Y^{C}_{cov}$. Here $C$ refers to
```

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
categorical covariates $S$, representing batch, donor, etc, is an optional input to the model.
```

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
$y^{C}_{ij}$, is generated by the following process:
```

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
parameters that depend on a cell-specific latent variable $z_i$ that captures underlying methylation state as well
```

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
with a diagonal covariance matrix. Here $y_i$ ($n_i$) is used as a shorthand to denote the concatenation of the numbers
```

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
Here we provide an overview of some of the tasks that MethylVI can perform. Please see {class}`scvi.external.MethylVI`
```

**@martinkim0 on `docs/user_guide/models/methylvi.md`:** ```suggestion
A MethylVI model can be pre-trained on reference data and updated with query data using {meth}`~scvi.external.MethylVI.load_query_data`, which then facilitates transfer of metadata like cell type annotations. See the {doc}`/user_guide/background/transfer_learning` guide for more information.
```

**@martinkim0 on `src/scvi/external/methylvi/_base_components.py`:** ```suggestion
    ) -> tuple[torch.Tensor, torch.Tensor]:
```

**@martinkim0 on `src/scvi/external/methylvi/_module.py`:** ```suggestion
    """PyTorch module for methylVI.
```

**@martinkim0 on `src/scvi/external/methylvi/_module.py`:** ```suggestion
```

**@ethanweinberger:** Hi @martinkim0 @canergen. Just wanted to check in to see if you had any feedback on this. Thanks!

**@martinkim0 (review, commented):** Hey, sorry for the delay in reviewing this. Left some minor comments about code style. One major comment: how would you feel about removing the `setup_anndata` method in favor of just having `setup_mudata`? This way we don't have to rely on the current modality placeholder code.

**@ethanweinberger on `src/scvi/model/_scvi.py`:** Thanks for the catch- fixed!

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** Makes sense to me. Done!

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** Done. Thanks for the tip!

**@ethanweinberger:** Hi @martinkim0 @canergen. Apologies for the delay in responding to the feedback.

@martinkim0 I accepted all of your style-related suggestions. Regarding your major comment on the placeholder modality code, I went ahead with your suggestion to have the model only support MuData objects (which allowed me to remove the placeholder stuff). Please let me know if you have more feedback or if I missed anything on my end!

**@ethanweinberger on `docs/user_guide/models/methylvi.md`:** When I attempted to implement this change, I ran into issues with precommit complaining about not being able to parse the subsequent code block. Is there anything else I need to do here?

**@canergen on `src/scvi/external/methylvi/_model.py`:** Can you add support for categorical covariates? We will deprecate batch_key soon'ish as it's confusing for users (difference between batch_key and categorical_covariate_key).

**@canergen on `src/scvi/external/methylvi/_model.py`:** We are currently adding this to the full DE code (three ways - smaller, larger, equal). I assume it's different here as you only test for larger and not for smaller?

**@canergen on `src/scvi/external/methylvi/_module.py`:** I assumed they can have different nu,ber of features. Why does it work here?

**@canergen on `src/scvi/external/methylvi/_module.py`:** If they all have the same shape, and there is only one modality per cell. Shouldn't we ask the user to concatenate before inputing to methylVI. I assume those things are clear but I'm struggling with the meaning of modality.

**@canergen on `src/scvi/external/methylvi/_utils.py`:** Do we still need this one, if we require MuData input?

**@canergen on `src/scvi/external/methylvi/_model.py`:** Are qz_store and px_store for all reasonable cases of modalities?

**@canergen:** Hi Ethan, taking over from Martin here. Can you help me with the definition of modalities. See my comments above. The rest LGTM.

**@canergen:** My suggestion is that we will merge it with the biorxiv version and the tutorials?

**@ethanweinberger on `src/scvi/external/methylvi/_utils.py`:** Thanks for the catch. Fixed!

**@ethanweinberger:** > Hi Ethan, taking over from Martin here. Can you help me with the definition of modalities. See my comments above. The rest LGTM.

Hey Can. Thanks for the feedback!

To clarify, a modality here represents a combination of cytosine context (e.g. CpG versus non-CpG) and sequence context (e.g. gene bodies versus promoter regions versus enhancer regions etc.). This interpretation of modality is similar to that previously used in the methylation section of the [MOFA+ paper](https://genomebiology.biomedcentral.com/articles/10.1186/s13059-020-02015-1). I see the easy potential for confusion though, so I've renamed references to "modality"/"modalities" to "context"/"contexts" instead.

While the Beta-Binomial likelihood is used for all of these contexts, I think it makes more sense to orga …

**@ethanweinberger on `src/scvi/external/methylvi/_module.py`:** See my reply to your top-level comment for details here. Modalities aren't guaranteed to have the same shape and we often will have more than one methylation modality/context per cell.

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** I think testing for both hyper/hypo-methylation (i.e., larger/smaller) would both be useful.

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** Done!

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** Thanks for the catch! As methylVI doesn't inherit from `RNASeqMixin` (and thus doesn't have access to the importance sampling weight calculation methods anyway), I removed this code.

**@ethanweinberger:** > My suggestion is that we will merge it with the biorxiv version and the tutorials?

Fine with me! It'll probably take a couple of months before we're ready to put the full preprint on biorxiv. That said, if you're planning on releasing scvi-tools 1.2 soon and want to have methylVI ready for that release, I'm happy to merge before the preprint is ready. Whatever works for you is fine with me :)

In the meantime, please let me know what you think of my responses to your latest round of comments.

**@canergen on `src/scvi/external/methylvi/_model.py`:** I'm missing it?

**@canergen on `src/scvi/external/methylvi/_module.py`:** Oh, you concatenate along the feature axis (not the cell axis). Makes sense now and thanks for the explaination.

**@canergen on `docs/user_guide/models/methylvi.md`:** @ori-kron-wis Can you provide some insight?

**@canergen on `docs/user_guide/models/methylvi.md`:** Missed this one. In that case we can merge as soon as the open threads are solved. Looks like all else is fixed.

**@canergen on `src/scvi/external/methylvi/_model.py`:** I guess the correct way would be to iterate over the layer fields and split the "mod" from above. I don't like treating adata_manager as a bucket of additional entries. You can have a small helper function that takes care of this before setting up the model and stores it under model.modalities.

**@canergen on `src/scvi/external/methylvi/_model.py`:** I'll ping you when we have added it there.

**@canergen on `src/scvi/external/methylvi/_model.py`:** You could do MethylVIModel -> METHYLVI (would be more inline with other models).

**@canergen:** Can yiu rebase to main? The tests should work now.

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** If you check one line below here in the code (line 139 in `_model.py`)  I've added the `categorical_covariate_keys` parameter as requested. I've also made the necessary changes to the module class to accommodate categorical covs.

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** In the latest version of the PR the class has been renamed to METHYLVI as requested

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** I agree that this initial solution wasn't great. To resolve this, I accessed the anndata manager within the model's `__init__` function and then retrieved the setup method args to get the modality/context names (see line 84 in the newest version of `_model.py`). Let me know what you think of this solution.

**@ethanweinberger:** @canergen just responded to your latest round of comments + rebased as requested. Let me know if you have any more feedback!

**@canergen on `src/scvi/external/methylvi/_model.py`:** self.get_anndata_manager(mdata, **required=True**)

**@canergen:** Hi @ethanweinberger thanks for the ping. One tiny comment. What's the status of the tutorial? We would release it with 1.3 but could merge it to main. @ori-kron-wis any blockers from your side?

**@ori-kron-wis:** We need to fix this pre-commit ruff errors and then we can merge to v1.3

**@ethanweinberger on `src/scvi/external/methylvi/_model.py`:** Done!

**@ethanweinberger:** @canergen @ori-kron-wis Thanks for the quick responses :)! I made your suggested change @canergen and fixed the ruff errors @ori-kron-wis.

As for the tutorial: I'm ready to open a PR on the tutorials repository whenever this PR is merged in.

**@ethanweinberger:** Hey @canergen @ori-kron-wis. Apologies for the spam- just wanted to check if we're good to merge now? I'm ready to open the tutorial PR whenever this gets in.

**@ori-kron-wis:** I merged. I validated the CUDA test locally (for some reason, the forked branch test did not run in our servers)

**@ethanweinberger:** Awesome thanks Ori! Will have tutorials ready for you soon.

## #3007: Change outlier detection for MRVI to ball admissibility calculation
**PR:** #3007 | **Last activity:** 2024-12-31T22:30:22Z
**State:** merged | **Author:** @justjhong | **Comments:** 6 | **Created:** 2024-10-02 | **URL:** https://github.com/scverse/scvi-tools/pull/3007

The outlier detection was mistakenly set to the "ap" (aggregated posterior) thresholding setting when it should have been the "ball" thresholding calculation.

The only changes in this pr are in the `get_outlier_cell_sample_pairs`, everything else is auto-linted.

**@PierreBoyeau on `src/scvi/external/mrvi/_model.py`:** Could you add a comment to describe the shape of the tensor of probs (inside the `device_get`)? It would make it easier to double check what we are summing/taking the max of.

**@PierreBoyeau on `src/scvi/external/mrvi/_model.py`:** Could you quickly update the docstring for this method?
Also, could you remind me what is the purpose of `threshs` again?

**@PierreBoyeau (review, approved):** LGTM, the two comments I have is to 1. maybe add an inline command to keep track of the object shape 2. update the doc!

**@justjhong on `src/scvi/external/mrvi/_model.py`:** its a threshold that determines if a cell-sample pair is admissible or not

**@canergen:** Can you also backport to 1.2.x otherwise the fox only becomes active in 1.3.x

**@justjhong:** @meeseeksdev backport to 1.2.x

## #3000: Update pyproject.toml
**PR:** #3000 | **Last activity:** 2024-12-29T16:38:41Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-09-30 | **URL:** https://github.com/scverse/scvi-tools/pull/3000

removal of gdown from requirements as it is not needed in cellassign tutorial

## #2999: Fix warning for DA function in MrVI
**PR:** #2999 | **Last activity:** 2024-12-29T16:38:40Z
**State:** merged | **Author:** @justjhong | **Comments:** 0 | **Created:** 2024-09-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2999

Mentioned in https://discourse.scverse.org/t/error-in-mrvi-differential-abundance/2486

## #2991: release: updated v1.2.0 and RTD for py312
**PR:** #2991 | **Last activity:** 2024-12-25T09:30:20Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2024-09-23 | **URL:** https://github.com/scverse/scvi-tools/pull/2991

**@canergen on `src/scvi/module/_totalvae.py`:** This is wrong. Pre 1.2 we want this activation function. I assume the assert statement was wrong.

**@ori-kron-wis on `src/scvi/module/_totalvae.py`:** this is a patch. please suggest a fix.

## #2989: Update pyproject.toml
**PR:** #2989 | **Last activity:** 2024-12-21T11:30:20Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-09-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2989

Added scib-metrics package to tutorials

## #2987: test: update the resolution test workflow
**PR:** #2987 | **Last activity:** 2024-12-21T08:30:14Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-09-22 | **Labels:** resolution tests | **URL:** https://github.com/scverse/scvi-tools/pull/2987

It was never passed

There's not really a strong incentive to get it passing as people should be using more up-to-date packages anyway

## #2960: docs: Counterfactual prediction user guide
**PR:** #2960 | **Last activity:** 2024-12-20T05:00:17Z
**State:** merged | **Author:** @justjhong | **Comments:** 5 | **Created:** 2024-09-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2960

Addresses #1176

**@canergen on `docs/user_guide/background/counterfactual_prediction.md`:** be careful

**@canergen on `docs/user_guide/background/counterfactual_prediction.md`:** and our model is reasonable well in generating y

**@canergen:** Two small comments. Do you have a suggestion how to review md files after rendering?

**@justjhong:** @canergen thanks for looking. To see the generated docs you can click the link generated by ci/cd

**@canergen:** Thanks. Rendering looks good. Can be merged after fixing the small two comments.

## #2983: Update pyproject.toml
**PR:** #2983 | **Last activity:** 2024-12-20T05:00:16Z
**State:** closed | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-09-20 | **Labels:** resolution tests | **URL:** https://github.com/scverse/scvi-tools/pull/2983

Update minimum required versions

## #3104: benoit-savary-commit
**PR:** #3104 | **Last activity:** 2024-12-19T15:00:40Z
**State:** closed | **Author:** @ghost | **Comments:** 0 | **Created:** 2024-12-19 | **URL:** https://github.com/scverse/scvi-tools/pull/3104

Implemented assignment's content for batch-effect correction in the single-cell model in the context of Stereoscope.

## #2973: update ruff rules
**PR:** #2973 | **Last activity:** 2024-12-19T10:04:12Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 15 | **Created:** 2024-09-16 | **URL:** https://github.com/scverse/scvi-tools/pull/2973

**@canergen on `tests/model/test_scvi.py`:** Why is this removed?

**@canergen on `tests/model/test_scvi.py`:** ?

**@ori-kron-wis on `tests/model/test_scvi.py`:** one of the new constraints does not allow more than 1 line under pytest raises error (only allow the line that casues the error which is the 1st line... so we never reach that 2nd one ).

**@canergen on `pyproject.toml`:** I meant to activate this. Any issues with it? We should otherwise leave the RUF100 active.

**@canergen on `pyproject.toml`:** Let’s leave it out. So uncomment again. It has currently no effect but it’s also style in scanpy and AnnData.

**@canergen on `pyproject.toml`:** Should we uncomment again? It has no effect in the code

**@canergen on `pyproject.toml`:** Add this again? I don’t have preference here.

**@canergen (review, approved):** See comments. Otherwise LGTM.

**@canergen on `tests/model/test_scvi.py`:** We should set adata and then run get_latent. So copy the first line out of the raise and add the second line.

**@canergen on `tests/model/test_scvi.py`:** It’s at least my take of what we are testing here. Does setting model.adata fail? Then we should refine the comment on this test.

**@ori-kron-wis on `tests/model/test_scvi.py`:** No, because model.adata = adata3 is what failing, We never reach the 2nd line.

**@ori-kron-wis on `pyproject.toml`:** Please suggest a fix on top and lets see tests finish again

**@canergen on `tests/model/test_scvi.py`:** Got it thanks.

**@canergen on `pyproject.toml`:** Remove those lines, we don't want to have it.

**@canergen on `pyproject.toml`:** Remove RUF line and activate RUF100 again.

## #2974: update docker to py3.12
**PR:** #2974 | **Last activity:** 2024-12-19T10:00:12Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-09-16 | **URL:** https://github.com/scverse/scvi-tools/pull/2974

## #2978: Update Dockerfile
**PR:** #2978 | **Last activity:** 2024-12-19T09:59:36Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-09-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2978

## #2959: docs: fix progress bar interactive style in RTD
**PR:** #2959 | **Last activity:** 2024-12-19T09:58:31Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 13 | **Created:** 2024-09-04 | **Labels:** enhancement | **URL:** https://github.com/scverse/scvi-tools/pull/2959

close https://github.com/scverse/scvi-tools/issues/2958

**@canergen on `src/scvi/data/_download.py`:** We have no requirement on scanpy in scvi-tools and would like to keep it (the one that have are optional imports). You are using a private (_XXX) function from scanpy, see the Zulip discussion from last week why this is a bad idea.

**@canergen on `src/scvi/utils/_track.py`:** Could we deprecate track all together and only use the lightning track?

**@ori-kron-wis on `src/scvi/data/_download.py`:** Yes of course. This will be removed once we figure out what works and what doesn't

**@ori-kron-wis on `src/scvi/utils/_track.py`:** I think we can, but it takes a bit more effort, and I would separate it from this PR to keep it small, the same as if we decide to remove the rich progress bar altogether

**@canergen on `src/scvi/data/_download.py`:** What’s this test about? To support old versions can we just bump the requirement?

**@canergen on `src/scvi/data/_download.py`:** Does this remove the file?

**@canergen on `src/scvi/utils/_track.py`:** This fixes the progress bar for training?

**@canergen (review, commented):** LGTM. See minor comments.

**@canergen:** Is the download copied from scanpy? Should we raise with them that having a developer API for this would be preferred?

**@ori-kron-wis on `src/scvi/utils/_track.py`:** yep

**@canergen on `src/scvi/data/_download.py`:** We should remove it as in the other function below we just import from auto. Can you check that the requirement is correct and we always install a tqdm version that has auto?

**@canergen on `src/scvi/data/_download.py`:** ipywidget is not used. Copy the import to line 4.

**@canergen on `src/scvi/data/_download.py`:** Is this a part of our requirements? Do we test this part of the code? Is this part necessary to download files in scvi.data?

## #2985: Update pyproject.toml
**PR:** #2985 | **Last activity:** 2024-12-19T09:01:02Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-09-20 | **URL:** https://github.com/scverse/scvi-tools/pull/2985

update ruff target version to py312

## #3101: Internship Assignment: Batch Effect Correction in RNADeconv
**PR:** #3101 | **Last activity:** 2024-12-18T16:11:09Z
**State:** closed | **Author:** @Trick5t3r | **Comments:** 2 | **Created:** 2024-12-17 | **URL:** https://github.com/scverse/scvi-tools/pull/3101

This pull request addresses the requested modifications for AzizLabAssignment.

Théo LE PENDEVEN

**@canergen:** Could one of the developers respond whether it was intended to be merged? Please fix the pre-commit then. Make batch optional to be backwards compatible and add an entry to CHANGELOG.

**@justjhong:** Please make this within your forked repo, not to the upstream repo @Trick5t3r

## #3102: Assignment
**PR:** #3102 | **Last activity:** 2024-12-18T16:10:55Z
**State:** closed | **Author:** @plevankiem | **Comments:** 1 | **Created:** 2024-12-17 | **URL:** https://github.com/scverse/scvi-tools/pull/3102

# Pull request for the assignment regarding the research internship at the Azizi Lab

Class and methods modified :
- RNADeconv.__init__
- RNADeconv._get_generative_inputs
- RNADeconv.generative
- RNADeconv.loss
- RNAStereoscope.__init__
- RNAStereoscope.setup_anndata

**@justjhong:** Please make this within your forked repo, not to the upstream repo @Kewij

## #3103: Internship Assignment : Batch Effect correction in Deconvolution of Spatial transcriptomics profiles
**PR:** #3103 | **Last activity:** 2024-12-18T16:10:35Z
**State:** closed | **Author:** @Mathixx | **Comments:** 1 | **Created:** 2024-12-18 | **URL:** https://github.com/scverse/scvi-tools/pull/3103

As per the Assignment, I have modified the following functions in order to implement a batch effect correction in the spatial deconvolution Modules of the RNAStereoscope model :

RNADeconv.init
RNADeconv._get_generative_inputs
RNADeconv.generative
RNADeconv.loss
RNAStereoscope.init
RNAStereoscope.setup_anndata

I have tested the following implementation in the following notebook : https://colab.research.google.com/drive/1guMxkfaDBrAXQavRVManOv5WlTPoFBvL?usp=sharing  where I follow the work done in https://docs.scvi-tools.org/en/stable/tutorials/notebooks/spatial/stereoscope_heart_LV_tutorial.html in order to show the efficiency of the Batch effect correction !

**@justjhong:** Please remake PR this within your forked repo, not to the upstream repo @Mathixx

## #3097: added batch effect correction in RNADeconv
**PR:** #3097 | **Last activity:** 2024-12-16T14:49:43Z
**State:** closed | **Author:** @Mathixx | **Comments:** 0 | **Created:** 2024-12-16 | **URL:** https://github.com/scverse/scvi-tools/pull/3097

## #2970: Drop Python 3.9
**PR:** #2970 | **Last activity:** 2024-12-15T10:00:15Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 12 | **Created:** 2024-09-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2970

close https://github.com/scverse/scvi-tools/issues/2966

**@canergen on `src/scvi/data/_built_in_data/_pbmc.py`:** why that change?

**@canergen on `src/scvi/data/_preprocessing.py`:** I don't get this strict=False thing.

**@canergen on `src/scvi/dataloaders/_concat_dataloader.py`:** same.

**@canergen on `src/scvi/external/cellassign/_module.py`:** again

**@canergen on `src/scvi/external/gimvi/_model.py`:** ...

**@canergen on `src/scvi/external/gimvi/_module.py`:** is this one correct? Does it expect a list with None

**@canergen on `src/scvi/nn/_base_components.py`:** again

**@canergen on `src/scvi/nn/_base_components.py`:** ...

**@ori-kron-wis on `src/scvi/external/gimvi/_module.py`:** This is what was written before. I think that because optional is inside the list it turned it into an option of a list of Nones to a list of np.ndarray

**@canergen (review, approved):** LGTM. Let's see strict=True.

**@ori-kron-wis on `src/scvi/nn/_base_components.py`:** Apparently strict=False required for base_component, otherwise tests not pass

**@ori-kron-wis:** integration (ubuntu-latest, 3.9)  is the legacy before the change and did not run; we expect this test to not appear once we merge this PR to main

## #2971: Update pyproject.toml for 1.1.6
**PR:** #2971 | **Last activity:** 2024-12-15T06:00:18Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-09-16 | **URL:** https://github.com/scverse/scvi-tools/pull/2971

This is for anndata to work with mudata for scvi-tools 1.1.x most recent release
for scvi >=1.2.x we will no longer support python 3.9 and this constraint will be redundant

## #2969: Update pyproject.toml
**PR:** #2969 | **Last activity:** 2024-12-14T09:00:20Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 1 | **Created:** 2024-09-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2969

**@ori-kron-wis:** close https://github.com/scverse/scvi-tools/issues/2967

## #3089: feat: Track validation loss by default
**PR:** #3089 | **Last activity:** 2024-12-12T18:56:42Z
**State:** closed | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-12-12 | **URL:** https://github.com/scverse/scvi-tools/pull/3089

## #2947: Fix solo bug with large batches
**PR:** #2947 | **Last activity:** 2024-12-08T18:00:36Z
**State:** closed | **Author:** @nictru | **Comments:** 2 | **Created:** 2024-08-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2947

Hello everyone,
this is my first time contributing here, so let me know if I got something wrong with the way I approached this.

I have a very large batch in an AnnData object. This batch has 803283 cells (and there are 10811 genes in the AnnData).

After training an scVI model, I ran the following:
`solo = scvi.external.SOLO.from_scvi_model(scvi_model, restrict_to_batch="<batch>")`
and got this error:
```
ValueError                                Traceback (most recent call last)
Cell In[109], line 1
----> 1 doublets = x[parent_inds[:, 0]] + x[parent_inds[:, 1]]

File ~/miniconda3/envs/scvi/lib/python3.12/site-packages/scipy/sparse/_csr.py:24, in _csr_base.__getitem__(self, key)
     22 def __getitem__(self, key):
     23     if self.ndim == 2:
---> 24         return super().__getitem__(key)
     26     if isinstance(key, tuple) and len(key) == 1:
     27         key = key[0]

File ~/miniconda3/envs/scvi/lib/python3.12/site-packages/scipy/sparse/_index.py:83, in IndexMixin.__getitem__(self, key)
     81         return self._get_arrayXint(row, col)
     82     elif isinstance(col, slice):
---> 83         return self._get_arrayXslice(row, col)
     84 else:  # row.ndim == 2
     85     if isinstance(col, INT_TYPES):

File ~/miniconda3/envs/scvi/lib/python3.12/site-packages/scipy/sparse/_csr.py:277, in _csr_base._get_arrayXslice(self, row, col)
    275     col = np.arange(*col.indices(self.shape[1]))
    276     return self._get_arrayXarray(row, co …

**@canergen:** While I have experienced similar issues in other parts of the code, I don't get why the proposed change fixes the issue. Both the old and new code generate int64 indices in my hands. Is this also the case for you?

**@canergen:** Closing here as it's not reproducible in my hands. Test below.

```
import scvi
from scvi.data import synthetic_iid
from scvi.external import SOLO
import scanpy as sc
import anndata as ad
import numpy as np
import pandas as pd
import numpy as np
from scipy.sparse import csr_matrix

m = int(5e7)
n_rows = int(1e6)  # Number of rows in the matrix
n_cols = int(1e4)  # Number of columns in the matrix

# Generate random indices for rows and columns
row_indices = np.random.randint(low=0, high=n_rows, size=m, dtype=np.int64)
col_indices = np.random.randint(low=0, high=n_cols, size=m, dtype=np.int64)

# Fill with ones
data = np.ones(m, dtype=np.float32)
sorted_indices = np.argsort(row_indices)
sorted_row_indices = row_indices[sorted_indices]
sorted_col_indices = col_indices …

## #2733: refactor(model): substitute save file names with constants
**PR:** #2733 | **Last activity:** 2024-12-08T10:14:32Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2733

`scvi.model.base._constants.SAVE_KEYS` now contains common constants for save and load functions.

## #2816: fix(dataloaders): sample without replacement for unlabeled obs
**PR:** #2816 | **Last activity:** 2024-12-08T10:11:34Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2816

closes #2729

## #2980: Manual merge ruff and version fixes into 1.2
**PR:** #2980 | **Last activity:** 2024-12-05T11:37:43Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-09-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2980

v1.2 manual merge with main before release

## #2951: fix(model) check duplicated gene in celltype marker table
**PR:** #2951 | **Last activity:** 2024-12-05T11:34:02Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2024-08-28 | **Labels:** P0 | **URL:** https://github.com/scverse/scvi-tools/pull/2951

close https://github.com/scverse/scvi-tools/issues/2837

added assertion error in cellAssign for checking duplicates in celltype markers

**@canergen (review, approved):** We only need the first check (ll 84-86). The second one is handled by AnnData.

**@canergen:** I think index.has_duplicates is a slightly better check for pandas to exclude duplicated indices. Can you add a test and CHANGELOG?

## #2940: Added PoissonVI Region Factors
**PR:** #2940 | **Last activity:** 2024-12-05T11:32:51Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 5 | **Created:** 2024-08-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2940

This will close Issue [2529](https://github.com/scverse/scvi-tools/issues/2529)

**@canergen (review, commented):** Is the bias optional? Please add changes to CHANGELOG.

**@canergen:** @ori-kron-wis Can you do manual backport.

**@ori-kron-wis:** > @ori-kron-wis Can you do manual backport.

why isn't the auto back porting not working for us (not just this PR)?

**@canergen:** It's usually conflicts (mainly changelog). If you do it manually, it shows you merge conflicts when you want to merge the branch into 1.2.X. Reason is mainly, we fork two branches of main, edit CHANGELOG in both and then try to merge both.

**@canergen:** If you want to dive deeper, there might be an option to flag files to keep both changes (incoming and existing) which is the correct policy for CHANGELOG.md but likely not for other files.

## #2938: Error in scanvi_ref multiclass accuracy calculation
**PR:** #2938 | **Last activity:** 2024-12-05T11:32:50Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 5 | **Created:** 2024-08-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2938

added -1 to the squeeze in order to deal with the case of dim==1 in a multiclass batch where there is 1 sample for the usage of scvi-> scanvi transfer learning

close https://github.com/scverse/scvi-tools/issues/2934

**@canergen:** As far as I understand it. It's not really for the case dim==1 but for the case .shape =(1,1). It doesn't require a comment and needs a CHANGELOG entry.

**@canergen on `CHANGELOG.md`:** Please refer to the class for the DataSplitter. And the message should be: 'Fix logging of accuracy for cases with 1 sample per class in scANVI'. I assume the transfer actually doesn't matter.

**@ori-kron-wis on `CHANGELOG.md`:** changed

**@canergen on `CHANGELOG.md`:** Feels like even Datasplitter is to much info. If you want to keep Dataspliter you should refer to the class correctly.
```suggestion
- Fix logging of accuracy for cases with 1 sample per class in scANVI {pr}`2938`.
```

**@canergen on `CHANGELOG.md`:** ```suggestion
```

## #2961: Remove dependency anndata 0.10.8
**PR:** #2961 | **Last activity:** 2024-12-04T18:30:38Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-09-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2961

## #2102: Add batch distributed sampler support for `AnnDataLoader`
**PR:** #2102 | **Last activity:** 2024-12-02T08:46:16Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 10 | **Created:** 2023-06-13 | **URL:** https://github.com/scverse/scvi-tools/pull/2102

-   [x] Closes #1226
-   [x] Tests added and passed if fixing a bug or adding a new feature
-   [x] All code checks passed.
-   [x] Added type annotations to new arguments/methods/functions.
-   [x] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature.
-   [x] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label.

## Changes

Adds `scvi.dataloaders._samplers.BatchDistributedSampler`, a wrapper class around `torch.utils.data.distributed.DistributedSampler` that allows us to access a minibatch with a single call to the dataset's getitem. This helps with efficient indexing into sparse arrays.

**@martinkim0:** Hi @bkmartinjr, this PR includes the changes for enabling multi-GPU training with AnnDatas. Still need to test a bit more on our end, but feel free to experiment with this, feedback would be appreciated!

**@bkmartinjr:** @martinkim0 - I will have a look.  I'm a newb so it will take me a bit to sort out how to use (I didn't see any sample code or tests that use it to train a model -- if I missed something, just LMK)

**@martinkim0:** @bkmartinjr Ah sorry, I forgot to include an example of how to use this. You can use
```
model.train(strategy="ddp_find_unused_parameters_true")
```
and it will use the distributedsampler automatically. I'll also write some test cases covering training.

**@bkmartinjr:** @martinkim0 - I have it working and so far no major issues.

I did notice that if I pass `earlystopping=True` to SCVI's `train()` method, it will generate an error.  Entirely possible this is my error.

```
Epoch 1/100:   1%|▋                                                                         | 1/100 [00:06<11:09,  6.77s/it, v_num=1, train_loss_step=733, train_loss_epoch=962]Traceback (most recent call last):
  File "/home/bruce/scvi/./multigpu.py", line 18, in <module>
    model.train(max_epochs=100, early_stopping=True, batch_size=4096, strategy="ddp_find_unused_parameters_true")
  File "/home/bruce/scvi-tools/scvi/model/base/_training_mixin.py", line 91, in train
    return runner()
  File "/home/bruce/scvi-tools/scvi/train/_trainrunner.py", line 99, in __call__
    self …

**@bkmartinjr:** Another question/issue: are other `ddp_*` strategies expected to work?  I found that:
* Works: ddp_spawn_find_unused_parameters_true, ddp_find_unused_parameters_true
* Fails:  ddp_fork_find_unused_parameters_true

Tested with SCVI model,  on the same config/host that works for other strategies.

`ddp_fork_find_unuxed_parameters_true` failure:
```
2023-06-14 14:09:14 1122652 INFO     Train model
GPU available: True (cuda), used: True
TPU available: False, using: 0 TPU cores
IPU available: False, using: 0 IPUs
HPU available: False, using: 0 HPUs
[rank: 0] Global seed set to 0
Initializing distributed: GLOBAL_RANK: 0, MEMBER: 1/2
[rank: 1] Global seed set to 0
Initializing distributed: GLOBAL_RANK: 1, MEMBER: 2/2
[W CUDAFunctions.cpp:109] Warning: CUDA initialization: CUDA dr …

**@bkmartinjr:** @martinkim0 - it doesn't seem to work with `JaxSCVI`.

Test case simply swapped JaxSCVI for SCVI (and I verified it runs fine if I omit `strategy=` from the`train()` call.

Trace:

```
Epoch 1/250:   0%|                                                                                                                                      | 0/250 [00:00<?, ?it/s]/home/bruce/scvi/venv/lib/python3.10/site-packages/lightning/pytorch/trainer/connectors/data_connector.py:372: UserWarning: You have overridden `transfer_batch_to_device` in `LightningModule` but have passed in a `LightningDataModule`. It will use the implementation from `LightningModule` instance.
  warning_cache.warn(
Traceback (most recent call last):
  File "/home/bruce/scvi/./multigpu.py", line 78, in <module>
    sys …

**@martinkim0:** @bkmartinjr

Re: DDP strategies
`"ddp_fork_find_unused_parameters_true"` does not work since the CUDA backend does not support the fork start method in multiprocessing, see [this article](https://pytorch.org/docs/stable/notes/multiprocessing.html).

Re: Early stopping metrics
Ah, this is because Lightning by default does not run validation steps. You can pass in this:
```
model.train(early_stopping=True, check_val_every_n_epoch=1)
```
You can also see the other available arguments for early stopping[here](https://github.com/scverse/scvi-tools/blob/main/scvi/train/_trainer.py#L95-L101).

We should probably set this automatically if `early_stopping` is passed in. Thoughts @adamgayoso?

**@martinkim0:** Support for concat and semisupervised dataloaders will be tackled in a different PR. This one just focuses on `AnnDataLoader`.

**@martinkim0:** Left to do:

- [x] Add `sync_dist` when distributed mode is enabled
- [x] Add more comprehensive tests

**@martinkim0:** The simulated distributed tests are causing the tests to time out. Not sure exactly what the source is, but it might be best to make these tests optional.

## #2948: added the future annotations import for many models functions
**PR:** #2948 | **Last activity:** 2024-11-26T12:30:52Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 6 | **Created:** 2024-08-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2948

**@canergen on `src/scvi/external/stereoscope/_model.py`:** Does it work when setting it up with None?

**@canergen on `src/scvi/model/_condscvi.py`:** Same here. I think it will fail with None

**@canergen on `src/scvi/model/_jaxscvi.py`:** DataLoader for JAX will fail?

**@canergen (review, approved):** Please check all uses of AnnData | None or remove them from now. You can merge afterwards.

**@canergen on `src/scvi/model/_amortizedlda.py`:** Has to be float | Sequence[float] | **None**

**@canergen on `src/scvi/model/_amortizedlda.py`:** Same.

## #2946: test for pytorch lightning v2.4
**PR:** #2946 | **Last activity:** 2024-11-25T21:00:31Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 2 | **Created:** 2024-08-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2946

**@ori-kron-wis:** I also made a DE tutorial diff between this branch build and the latest we had in our release (scvi v1.1.0)
It can be shown here:  https://github.com/scverse/scvi-tutorials/pull/309

**@ori-kron-wis:** we will remove the upper bound of lightning from the feedstock repo
https://github.com/conda-forge/scvi-tools-feedstock/pull/52

## #2945: test for pytorch lightning v2.4
**PR:** #2945 | **Last activity:** 2024-11-24T14:00:36Z
**State:** closed | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-08-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2945

## #2944: test for RTD setuptools version for 1.1.x
**PR:** #2944 | **Last activity:** 2024-11-23T11:00:22Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-08-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2944

## #2923: fix[train] flag to make jax deterministic if seed is manually set
**PR:** #2923 | **Last activity:** 2024-11-12T19:22:50Z
**State:** merged | **Author:** @justjhong | **Comments:** 3 | **Created:** 2024-07-31 | **URL:** https://github.com/scverse/scvi-tools/pull/2923

Addresses #2911

**@canergen (review, commented):** Thanks. LGTM. Can you add a release note as fix?

**@canergen:** @MeeseeksDev backport to 1.2.x

**@canergen:** @meeseeksdev backport to 1.2.x

## #2956: Update to ruff rules. Changed code to pass these tests
**PR:** #2956 | **Last activity:** 2024-11-12T19:19:48Z
**State:** closed | **Author:** @canergen | **Comments:** 2 | **Created:** 2024-08-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2956

Added rules:

    "PT", # pytest style
    "NPY", # numpy formatting
    "TCH", # flake8-type-checking
    "FA", # flake8-future-annotations

**@canergen:** @ori-kron-wis future imports all corrected. We can think about adding NPY002 (random generator), PT011 (raise ValueError not allowed). TD TODO rules, which require every TODO to have an issue, author and restructures TODO (I'm not in favor of doing it before we haven't cleaned up the TODOS).

**@ori-kron-wis:** Following the merging of https://github.com/scverse/scvi-tools/pull/2970, and major code base change needed for it and for the updated ruff rules, we close this PR and reOpen it from scratch

## #2926: [fix]train: Enable option to drop last batch.
**PR:** #2926 | **Last activity:** 2024-11-05T04:30:29Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-08-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2926

Adresses #2448

## #2929: fix(train) enable drop last option
**PR:** #2929 | **Last activity:** 2024-11-05T04:30:26Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-08-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2929

## #2930: Revert "Backport PR #2926 on branch 1.2.x (Enable option to drop last batch.)"
**PR:** #2930 | **Last activity:** 2024-11-05T04:00:45Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-08-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2930

Reverts scverse/scvi-tools#2927

## #2924: feat[train] persistent_workers SCVI
**PR:** #2924 | **Last activity:** 2024-11-05T04:00:35Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-08-04 | **Labels:** hub, P0 | **URL:** https://github.com/scverse/scvi-tools/pull/2924

opened persistent_workers (a pytorch dataloader parameter in case of num_workers>0) to scvi settings, the same as we did for num_workers & the same as was done in CZI

## #2928: Revert "[fix]train: Enable option to drop last batch."
**PR:** #2928 | **Last activity:** 2024-11-05T03:30:27Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-08-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2928

Reverts scverse/scvi-tools#2926

## #2867: fix(module): address shape mismatch for scanvae loss n_samples
**PR:** #2867 | **Last activity:** 2024-10-28T17:02:40Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 11 | **Created:** 2024-06-28 | **URL:** https://github.com/scverse/scvi-tools/pull/2867

closes #2429

**@canergen on `src/scvi/module/_utils.py`:** o.size(-2) should work for both.

**@canergen on `src/scvi/module/_scanvae.py`:** .sum(dim=-1)

**@canergen on `src/scvi/module/_scanvae.py`:** this line requires a more complex transpose (preferred like torch.transpose(values, -1, -2) ) or requires using torch.einsum.

**@canergen on `src/scvi/module/_scanvae.py`:** Remove this check with self.n_labels>1 again.

**@canergen on `src/scvi/module/_utils.py`:** Have you removed this function? Is it not in use at other locations?

**@ori-kron-wis on `src/scvi/module/_utils.py`:** not so sure what you meant. o.size(-2) gave me 128 which is like o.size(1). This is from Martin's solution.

**@canergen on `src/scvi/module/_utils.py`:** You call here batch_size = o.size(1) and for ndim=2 batch_size = o.size(0). It's nicer to call o.size(-2) and do it outside of the if statement.

**@ori-kron-wis on `src/scvi/module/_scanvae.py`:** This comes from the previous solution, which was fine (or was it), for the case of n_labels>1 and n_samples==1. But I can say it also work with your solution

**@ori-kron-wis on `src/scvi/module/_scanvae.py`:** This comes from the previous solution, which was fine, for the case of n_labels>1 and n_samples==1

**@ori-kron-wis on `src/scvi/module/_utils.py`:** This is from Martin's solution. Not seem to be used anywhere now.
There are more functions with the name iterate, but not for this module.

**@ori-kron-wis on `src/scvi/module/_utils.py`:** got it.

## #2915: fix(model) get_normalized_expression support
**PR:** #2915 | **Last activity:** 2024-10-28T17:02:31Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-07-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2915

Adds support for RNASeqMixin in CondSCVI. Adds support for all distributions with latent library size for get_normalized_expression.

## #2916: feat(dataloaders) Issue warning if last batch to small.
**PR:** #2916 | **Last activity:** 2024-10-28T05:30:27Z
**State:** merged | **Author:** @canergen | **Comments:** 1 | **Created:** 2024-07-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2916

Warning if last batch contains less than 3 cells. Asking to change the batch size.

**@canergen:** @meeseeksdev backport to 1.2.X

## #2632: Update _trainingplans.py
**PR:** #2632 | **Last activity:** 2024-10-24T09:00:41Z
**State:** closed | **Author:** @canergen | **Comments:** 1 | **Created:** 2024-03-26 | **Labels:** P0 | **URL:** https://github.com/scverse/scvi-tools/pull/2632

Disable adversarial training when using a single batch.

**@martinkim0 (review, commented):** LGTM! A test + release note would be nice

## #2914: fix(train) disable adversarial classifier for a single batch
**PR:** #2914 | **Last activity:** 2024-10-24T08:30:27Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-07-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2914

Adversarial classifier was beforehand also activated on single batches which leads to None errors. Raises a warning now and disables the adversarial classifier.

## #2805: Fix for get_normalized_expression
**PR:** #2805 | **Last activity:** 2024-10-24T08:30:27Z
**State:** closed | **Author:** @lauradmartens | **Comments:** 1 | **Created:** 2024-05-17 | **Labels:** P0 | **URL:** https://github.com/scverse/scvi-tools/pull/2805

There is currently a problem when using the scvi model with `gene_likelihood='poisson'` and trying to get the normalized expression:

```
vae = scvi.model.SCVI(
    adata,
    gene_likelihood='poisson'
)
vae.get_normalized_expression(
    adata=adata,
    library_size="latent",
)
```
It throws the error:
```
RNASeqMixin.get_normalized_expression(self, adata, indices, transform_batch, gene_list, library_size, n_samples, n_samples_overall, weights, batch_size, return_mean, return_numpy, **importance_weighting_kwargs)
    257 inference_kwargs = {"n_samples": n_samples}
    258 inference_outputs, generative_outputs = self.module.forward(
    259     tensors=tensors,
    260     inference_kwargs=inference_kwargs,
    261     generative_kwargs=generative_kwargs,
    262     compute_loss=False,
    263 )
--> 264 exp_ = getattr(generative_outputs["px"], generative_output_key)
    265 exp_ = exp_[..., gene_mask]
    266 exp_ *= scaling


AttributeError: 'Poisson' object has no attribute 'mu'
```

In the current implementation the `get_normalized_expression` fails for all likelihood that are not `zinb/nb` because `generative_outputs["px"]` does not have the attribute `mu`.

I tried to make a fix for the Poisson likelihood but I am unsure what exactly you would like to use for the normal distribution.

**@canergen:** Hi Laura, LGTM. Sorry for the late reply. I think it would make things clearer to define mu=rate within the reconstruction losses, so every reconstruction loss has a "mu". I went ahead and implemented this in #2915. The code will be released in scvi-tools version 1.2.

## #2913: fix(module) TotalVI fix activation background
**PR:** #2913 | **Last activity:** 2024-10-24T04:00:26Z
**State:** merged | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-07-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2913

In the totalVI decoder, we were stacking two exponential activation functions. This was producing numerical instabilities. We replace this with a softplus activation function to increase numerical instability. Code is backwards compatible. Default has changed.

## #2912: Revert "feat(dataloaders): add argument for custom data split indexes"
**PR:** #2912 | **Last activity:** 2024-10-23T23:30:27Z
**State:** closed | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-07-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2912

Reverts scverse/scvi-tools#2902. Add back porting

## #2910: test(model) fixes errors in testing closeness on GPU
**PR:** #2910 | **Last activity:** 2024-10-23T21:30:20Z
**State:** merged | **Author:** @canergen | **Comments:** 1 | **Created:** 2024-07-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2910

Fixes tests.

**@canergen:** @martinkim0 does this need a label of merge_on_backport ?

## #2902: feat(dataloaders): add argument for custom data split indexes
**PR:** #2902 | **Last activity:** 2024-10-23T04:30:25Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 39 | **Created:** 2024-07-16 | **URL:** https://github.com/scverse/scvi-tools/pull/2902

a branch to handle several data splitting issues

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** I like the use of `external_indexing` to contain all data split indices instead of having separate arguments for training and validation. To make it more concise, we could remove `use_external_indexing` and assume that `external_indexing` will be used when it is not `None`

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** ```suggestion
        A list of data split indexes in the order of training, validation, and test sets.
```
nit: Since our docs will render type annotations directly, we can remove type references in argument docstrings for less redundancy.

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** We should also mention that validation and test are not required

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** nit: For our code style it's preferable to use `not isinstance(external_indexing, list))`

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** Applicable to other lines in this function as well.

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** This will fail if `len(external_indexing) < 2)`, same for the `external_indexing[2] is None` check below.

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** For the sake of not repeating these checks explicitly for each element, you can do something like:
```
if not all(isinstance(elem, np.ndarray) for elem in external_indexing)):
   # raise error here
```
No need to specify which element is not the correct type - I think the users can figure that out.

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** I think this scenario OK to have - some users may wish to leave out some observations. We can still raise a warning here though.

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** We can also make the typing more explicit here with `Optional[list[npt.ArrayLike]]`

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** Since `validate_data_split` is now trying to handle two sets of arguments (one for `train_size` and the other for `external_indexing`), maybe we can refactor this out into two functions instead. What do you think?

**@martinkim0 on `tests/dataloaders/test_datasplitter.py`:** Ideally we should also be testing for error cases (overlapping indexes, missing input arguments, etc). You can do this with `with pytest.raises`.

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** An edge case for this check is if any of the indexes contains duplicate elements, e.g., the train split having `[1, 2, 3, 1]`.

**@martinkim0 on `src/scvi/dataloaders/_data_splitting.py`:** One way to address this would be to convert each element in the input list to a numpy set. This will also make the `np.intersect1d` checks below faster.

**@martinkim0 (review, dismissed):** Great start! One major comment regarding refactoring the logic here into two separate functions, and some minor comments about code style, error checks, and testing.

Could you also add a release note under `CHANGELOG.md` in the same format as the other entries? This can go under the `1.2.0` release.

Also, if you have time, feel free to use the newer Python 3.10+ type annotations in `src/scvi/dataloaders/_data_splitting.py` by adding a `from __future__ import annotations` at the top of the file.

**@martinkim0:** I'm also going to go ahead and change the title of the PR to match our [commit convention](https://docs.scvi-tools.org/en/latest/developer/maintenance.html#conventional-commits).

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** Make sense

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** gotcha. done.

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** OK I see.

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** Sure, I actually added here handling for the case where the 2nd or 3rd arrays are even not given to us, and imputed that . But made it now more compact.

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** it is now different

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** alright

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** I would keep only the intersection part and add np.unique(s)

I didn't think about duplicates.
The problem is not only here, the user can insert duplicate indexes per set (not overlapping) and its train/test/valid will hold duplicate rows. I don't think it makes sense. but maybe he will want to up/down sample for some reason.

I added to raise a warning for duplicates per set

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** Can you elaborate? Wouldn't this be much more challenging to implement and manage?

**@ori-kron-wis on `tests/dataloaders/test_datasplitter.py`:** Of course

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** change to sets in the beginning of validation and use that further on code.
refactor only the validation function  to 2 functions
We want to implement it in the semi-supervised class as well (divide to labeld/unlabled)

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** indexing = indices

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** and not = are not.
Left empty = setting it to None or not using it?

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** what's tp?

**@canergen on `src/scvi/dataloaders/_data_splitting.py`:** Should be n_unlabeled_train?

**@canergen on `src/scvi/external/gimvi/_model.py`:** and =are
indexes = indices

**@canergen on `tests/dataloaders/test_datasplitter.py`:** We should test here also all modules with specific exceptions. I.e. pyro, contrastive, scanvi, scvi. Those tests should go in the respective module tests. The error with n_unlabelled above should throw an error in the scANVI test but not in the tests here.

**@canergen (review, commented):** Please add the requested tests and fix the typos in the documentation and explain how to set indices to empty in the docstring. Afterwards fine and can be merged.

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** done

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** Both will work actually:
external_indexing=[train_ind,None,None]
external_indexing=[train_ind]
In both cases, valid and test indices will be imputed with empty np.arrays
But it must be a list of list beforehand

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** type - need to be to

**@ori-kron-wis on `src/scvi/external/gimvi/_model.py`:** fixed

**@ori-kron-wis on `src/scvi/dataloaders/_data_splitting.py`:** yes missed that

**@ori-kron-wis on `tests/dataloaders/test_datasplitter.py`:** Yes you are correct.
I added those tests, but LMK if I missed some cases.
I wasn't sure about pyro tough. Can we discuss as well?

**@canergen:** Hi @martinkim0 and @ori-kron-wis does it have to be merged again(?) after adding on-merge: backport to 1.2.X?

## #1591: DestVI changed l1 loss. Expected proportions
**PR:** #1591 | **Last activity:** 2024-10-20T07:00:45Z
**State:** closed | **Author:** @canergen | **Comments:** 4 | **Created:** 2022-07-03 | **URL:** https://github.com/scverse/scvi-tools/pull/1591

Uses proportions computed in other deconvolution method to infer cell activation state of those cells. Application activation for e.g. Cell2Location results. L1 loss changed. Still in discussion.
Optional obsm field.

**@justjhong (review, commented):** Optional Obsm field implementation looks good to me

**@adamgayoso:** @cane11 any reason to keep this open?

**@canergen:** @martinkim0 It's the version of destVI we are using for Curio data (other sparsity regularization). Can you have a pass?

**@martinkim0 on `scvi/model/_destvi.py`:** I feel like this argument would be clearer if we separate it out into two arguments: `celltype_regularization: Literal["l1", "entropy"] | None = None` and `celltype_regularization_weight: float | None = None`

## #2903: ci: change cuda test to ghcr image
**PR:** #2903 | **Last activity:** 2024-10-15T17:31:38Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-17 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2903

## #2901: style: change to isinstance checks
**PR:** #2901 | **Last activity:** 2024-10-13T20:00:38Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2901

## #2897: build: add release branches to image build
**PR:** #2897 | **Last activity:** 2024-10-10T23:31:02Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-12 | **URL:** https://github.com/scverse/scvi-tools/pull/2897

## #2899: build: fix ref check in image build
**PR:** #2899 | **Last activity:** 2024-10-10T23:01:48Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-12 | **URL:** https://github.com/scverse/scvi-tools/pull/2899

## #2898: build: add image build for release branch
**PR:** #2898 | **Last activity:** 2024-10-10T22:32:56Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-12 | **URL:** https://github.com/scverse/scvi-tools/pull/2898

## #2894: build: fix docker cache ref
**PR:** #2894 | **Last activity:** 2024-10-10T01:01:04Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2894

## #2893: build: add build registry cache
**PR:** #2893 | **Last activity:** 2024-10-10T00:00:44Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2893

## #2892: build: add write permissions to build image
**PR:** #2892 | **Last activity:** 2024-10-09T23:31:00Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2892

## #2891: build: add dockerfile
**PR:** #2891 | **Last activity:** 2024-10-09T23:30:40Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2891

## #2887: docs: update tutorials workflow docs
**PR:** #2887 | **Last activity:** 2024-10-06T21:00:34Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2887

## #2885: ci: add automated tutorials update workflow
**PR:** #2885 | **Last activity:** 2024-10-06T20:30:45Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2885

## #2882: docs: update release workflow documentation
**PR:** #2882 | **Last activity:** 2024-09-30T17:09:31Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2882

## #2998: release: SCVI-Tools v1.2.0 Release
**PR:** #2998 | **Last activity:** 2024-09-30T05:23:17Z
**State:** merged | **Author:** @ori-kron-wis | **Comments:** 0 | **Created:** 2024-09-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2998

close https://github.com/scverse/scvi-tools/issues/2889

## #2877: release: add 1.1.5 release
**PR:** #2877 | **Last activity:** 2024-09-28T21:30:23Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2877

## #2875: ci: update release workflow for correct ref
**PR:** #2875 | **Last activity:** 2024-09-28T21:30:18Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2875

## #2878: Backport PR #2877 on branch 1.1.x (release: add 1.1.5 release)
**PR:** #2878 | **Last activity:** 2024-09-28T21:00:25Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2878

## #2879: release: update template for link
**PR:** #2879 | **Last activity:** 2024-09-28T21:00:23Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2879

## #2872: release: add date for 1.1.4
**PR:** #2872 | **Last activity:** 2024-09-28T20:30:30Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2872

## #2876: backport: add release note template for release
**PR:** #2876 | **Last activity:** 2024-09-28T20:30:27Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2876

## #2874: ci: add git email for release
**PR:** #2874 | **Last activity:** 2024-09-28T20:30:19Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2874

## #2870: feat(external): add return_logits to solo predict for reproducibility
**PR:** #2870 | **Last activity:** 2024-09-28T20:00:37Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2870

closes #2869.

## #2871: Backport PR #2870 on branch 1.1.x (feat(external): add return_logits to solo predict for reproducibility)
**PR:** #2871 | **Last activity:** 2024-09-28T20:00:36Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2871

## #2865: docs: add faq
**PR:** #2865 | **Last activity:** 2024-09-25T18:30:40Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-06-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2865

closes #2288

**@martinkim0 on `docs/conf.py`:** This line ensures that left and right TOCs are not expanded by default

## #2863: docs: add release entry for 1.1.4
**PR:** #2863 | **Last activity:** 2024-09-24T23:30:44Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2863

## #2864: Backport PR #2863 on branch 1.1.x (docs: add release entry for 1.1.4)
**PR:** #2864 | **Last activity:** 2024-09-24T23:30:40Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2864

## #2861: release: bump version to 1.1.4
**PR:** #2861 | **Last activity:** 2024-09-24T23:01:14Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2861

## #2860: ci: update release workflow
**PR:** #2860 | **Last activity:** 2024-09-24T23:01:08Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2860

## #2859: ci: add initial release workflow overhaul
**PR:** #2859 | **Last activity:** 2024-09-24T22:30:45Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2859

## #2858: docs: update developer docs
**PR:** #2858 | **Last activity:** 2024-09-24T22:30:43Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2858

adds developer documentation for our CI and docs.

## #2743: build: fail rtd on warnings
**PR:** #2743 | **Last activity:** 2024-09-24T22:01:49Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2743

## #2857: refactor: remove jax usage in data utils
**PR:** #2857 | **Last activity:** 2024-09-24T21:30:45Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2857

## #2856: build: specify all direct dependencies in pyproject
**PR:** #2856 | **Last activity:** 2024-09-24T21:30:43Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2856

reverts #2669.

realized it's not best practice to exclude direct dependencies in the pyproject, even though they're included as indirect ones.

## #2854: feat: add support for scipy 1.14.0
**PR:** #2854 | **Last activity:** 2024-09-24T21:02:03Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2854

scipy 1.14.0 has an expired deprecation for the .A attribute of sparse arrays and matrices, which can be replaced with a call to array().

## #2853: Backport PR #2852 on branch 1.1.x (release: update tutorials and 1.1.3 release date)
**PR:** #2853 | **Last activity:** 2024-09-24T20:31:24Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2853

## #2852: release: update tutorials and 1.1.3 release date
**PR:** #2852 | **Last activity:** 2024-09-24T20:31:17Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2852

## #2848: refactor(autotune): change search space keys spec
**PR:** #2848 | **Last activity:** 2024-09-16T23:00:34Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2848

## #2845: Backport PR #2843 on branch 1.1.x (build: upper bound numpy 2.0)
**PR:** #2845 | **Last activity:** 2024-09-15T22:30:29Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2845

## #2846: Backport PR #2841 on branch 1.2.x ([pre-commit.ci] pre-commit autoupdate)
**PR:** #2846 | **Last activity:** 2024-09-15T22:00:34Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2846

## #2843: build: upper bound numpy 2.0
**PR:** #2843 | **Last activity:** 2024-09-15T21:30:58Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2843

## #1957: Modifications to scVI that improve preservation of biological variance while correcting known tech effects
**PR:** #1957 | **Last activity:** 2024-09-09T17:49:42Z
**State:** closed | **Author:** @vitkl | **Comments:** 3 | **Created:** 2023-03-14 | **Labels:** P2 | **URL:** https://github.com/scverse/scvi-tools/pull/1957

Implementing changes proposed in https://github.com/scverse/scvi-tools/issues/1903#issuecomment-1466746644

1. [library variance weight](https://github.com/scverse/scvi-tools/pull/1957/commits/ae9899aa12ae0d5477986f17babc697f282a6193) the prior `l_sigma` is an overestimate of the total variance attributed to the technical effect. A potential fix (and an easy fix) would be adding a hyperparameter to allow the user to reduce variance using a simple weight.

2. [softplus library activation](https://github.com/scverse/scvi-tools/pull/1957/commits/17c04c3b140e973704d757ee2668a4819378f30b) Indeed it is possible that softplus would make the computation more stable.

3. [library_n_hidden](https://github.com/scverse/scvi-tools/pull/1957/commits/6700b86a8b881e5e7c497d3400e71f7e46dd1c02) I assume that the encoder network size, n_hidden is the same both for `z` and `l` which in my example is a pretty large number. This would mean that the network is massively overparameterised. In my trials of amortizing inference for cell2location I observed that such 1d parameters need to be amortized with a much smaller network to achieve numerical stability and avoid loss increase (n_hidden=10). Is it possible to change n_hidden exclusively for this parameter? If yes I would like to try this and report results.

4. [not use_observed_lib_size means scale_activation="softplus"](https://github.com/vitkl/scvi-tools/commit/ef3978ade7e02a5ea48c4ae8810d90c180fc9fd1)

**@vitkl:** Hi @adamgayoso

Would be great to know what you think about these changes

**@vitkl:** Summary of the changes

1. Additive background term for every batch (batch_key):
        * Correcting for ambient RNA while not requiring the use of empty droplets & associated scalability/access issues
        * Combines cell2location batch correction features with scVI, but requires changing decoder transformation to softplus, encoder for y_c:
                   `d_cg ~ NB((mu_cg + s_eg) * y_c, alpha_eg)`              `d_cg ~ NB(mu_cg * y_c, alpha_eg)`
                   `mu_cg = softplus(DecoderNN(latent_cf))`                  `mu_cg = softmax_c(DecoderNN(latent_cf))`
                   `y_c = EncoderNN(d_cg, n_hidden=32)`
2. Regularising overdispersion alpha_eg to push NB towards Poisson:
        * Adding regularization term to loss
2. More constrained decoder not using batch …

**@canergen:** Closing here per our discussion. Please reopen when you are ready to merge it.

## #2831: feat(autotune): add support for ray 2.24
**PR:** #2831 | **Last activity:** 2024-09-07T22:30:22Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2831

ray 2.24 apparently removed the local_dir argument from RunConfig, which should now be equivalent to storage_path (we were specifying both arguments as settings.logging_dir before). this commit just removes the local_dir argument on our end from autotune.Experiment.

see https://github.com/scverse/scvi-tools/actions/runs/9435814911/job/25989750995 for an example failure.

## #2828: fix(external): add save load mrvi tests and fix pickling
**PR:** #2828 | **Last activity:** 2024-09-03T17:30:24Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-06-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2828

closes #2813

**@justjhong (review, approved):** Nice find, thats a weird bug

## #2578: Reference mapping with MuData-based models
**PR:** #2578 | **Last activity:** 2024-09-01T23:30:41Z
**State:** merged | **Author:** @ethanweinberger | **Comments:** 13 | **Created:** 2024-02-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2578

(Addresses #2393) While certain multimodal models (e.g. totalVI) can be used with either `AnnData` or `MuData` objects, currently the `ArchesMixin` class only supports `AnnData`-based models and so reference mapping cannot be performed with `MuData`-based models. This PR thus extends `ArchesMixin` class to handle MuData-based models by making appropriate changes to the `load_query_data` function and adding a new `prepare_query_mudata` function.

@martinkim0 my initial PR is still a work-in-progress (e.g. no unit tests yet), but I thought it would be helpful to get some initial feedback from you. To avoid duplicating code, my instinct for the `prepare_query_mudata` function was to essentially be a lightweight wrapper that calls `prepare_query_anndata` for each modality in the `MuData` object. However, when attempting to do this naively I quickly ran into issues with `var_names` for `MuData` objects being saved as a single list for all modalities. In particular, because variable names don't have identifiers for their modality of origin, I ran into issues where e.g. a protein-modality-`AnnData` would erroneously be padded with zeros for "missing" RNA-modality features. To work around this, I modified the base `save` function such that variable names are saved as a dictionary (with modalities as keys) for `MuData` objects.

This worked (as in, my code ran without errors and current tests still pass), but I imagine this would lead to backwards incompatibility issues for previo …

**@martinkim0 (review, commented):** Thanks for taking a stab at this! You're right - it looks like we should save var_names separately for each modality, so it's unfortunate that we don't already do this.

This would actually be a great feature to include in our v2 release, since our plan is to rework large parts of the codebase. So there would be no issue with backwards compatibility.

The other alternative is to use this new save method from now on, with the caveat that we'd have to implement a method to convert "legacy" MuData saves (similar to [`convert_legacy_save`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.convert_legacy_save)).

I'm personally leaning more towards the first option since there would be less room for user confusion and …

**@martinkim0 on `scvi/model/base/_archesmixin.py`:** nit: need to import from `mudata` since we don't directly depend on `muon`

**@ethanweinberger:** @martinkim0 with the closing of #2769, I've gone ahead and taken another stab at this PR.

The biggest change now compared to main is that I factored out most of the old code in `prepare_query_anndata` into a new function `_pad_and_sort_query_anndata` that's reused across `prepare_query_anndata` and a new `prepare_query_mudata` method.

Let me know what you think/if there's anything else you'd like in this PR in terms of testing/documentation/etc.

**@ethanweinberger:** Hi @martinkim0. Just wanted to check in to see if you had any feedback for the latest version of this PR. Thanks!

**@martinkim0 on `src/scvi/model/base/_archesmixin.py`:** typing here would be great!

**@martinkim0 on `src/scvi/model/base/_archesmixin.py`:** this could be replaced by a call to `scvi.model.base._save_load._get_var_names`

**@martinkim0 (review, commented):** Thanks a lot! This looks great - I think refactoring out `_pad_and_sort_query_anndata` makes a lot of sense. Just left some minor comments regarding typing and getting var names.

One last thing: could you add a test for `prepare_query_mudata` as well as a release note in `CHANGELOG.md` (this can go under the v1.2 release).

**@ethanweinberger on `src/scvi/model/base/_archesmixin.py`:** Done. Thanks for the pointer!

**@ethanweinberger on `src/scvi/model/base/_archesmixin.py`:** Done

**@ethanweinberger:** > Thanks a lot! This looks great - I think refactoring out `_pad_and_sort_query_anndata` makes a lot of sense. Just left some minor comments regarding typing and getting var names.
>
> One last thing: could you add a test for `prepare_query_mudata` as well as a release note in `CHANGELOG.md` (this can go under the v1.2 release).

Added the requested typing + incorporated your suggestion on `._get_var_names`. For testing I added a new test `test_scarches_mudata_prep_layer` in `test_totalvi.py` analogous to `test_scarches_data_prep_layer` in `test_scvi.py`.

**@martinkim0 (review, approved):** LGTM! thanks a lot for addressing the comments

**@martinkim0 on `CHANGELOG.md`:** ```suggestion
- Add support for reference mapping with {class}`mudata.MuData` models to {class}`scvi.model.base.ArchesMixin` {pr}`2578`.
```

**@martinkim0 on `CHANGELOG.md`:** ```suggestion
- Add support for reference mapping with {class}`mudata.MuData` models to
    {class}`scvi.model.base.ArchesMixin` {pr}`2578`.
```

## #2824: docs: remove left nav icons
**PR:** #2824 | **Last activity:** 2024-09-01T22:01:02Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2824

## #2822: refactor: remove unused file
**PR:** #2822 | **Last activity:** 2024-09-01T21:30:43Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2822

## #2818: Backport PR #2816 on branch 1.1.x (fix(dataloaders): sample without replacement for unlabeled obs)
**PR:** #2818 | **Last activity:** 2024-08-31T09:01:06Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2818

## #2507: Test with Metal backend
**PR:** #2507 | **Last activity:** 2024-08-31T09:00:58Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-13 | **Labels:** metal tests | **URL:** https://github.com/scverse/scvi-tools/pull/2507

## #1052: Fast nb when data known to be sparse
**PR:** #1052 | **Last activity:** 2024-08-30T07:30:56Z
**State:** closed | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2021-05-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1052

Fixes #1038

## #1056: Basic batch effect correction for Stereoscope model
**PR:** #1056 | **Last activity:** 2024-08-27T23:30:55Z
**State:** closed | **Author:** @justjhong | **Comments:** 1 | **Created:** 2021-05-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1056

[Associated Colab notebook](https://colab.research.google.com/drive/1GFedgtyNHG_ZkkguMXxpYf93LAHfDKbn?usp=sharing)

This PR introduces latent batch-effect correction variables in RNADeconv Module (ScModel for Stereoscope).

**@adamgayoso:** Closing for now...

## #1059: Adding mixin classes for pyro training and posterior sampling
**PR:** #1059 | **Last activity:** 2024-08-27T18:31:18Z
**State:** merged | **Author:** @vitkl | **Comments:** 79 | **Created:** 2021-05-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1059

This PR adds mixin classes for

1. For pyro training
2. posterior sampling.

It also fixes an issue where pyro model history was erased on load

Fixes #1031

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** this is a relic of the older versions and can be removed

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** we have a custom wrapper for tqdm. See here:

https://github.com/YosefLab/scvi-tools/blob/6dae6482efa2d235182bf4ad10dbd9483b7d57cd/scvi/data/_built_in_data/_download.py#L43-L45

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** torch no grad decorator so you can remove all detach calls.

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** eval should be called in the training procedure. So I'd remove this

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** `next(iter(train_dl))`

**@adamgayoso on `tests/models/test_pyro.py`:** why comment this out?

**@adamgayoso on `tests/models/test_pyro.py`:** the training plan actually sets n_obs automatically (see https://github.com/YosefLab/scvi-tools/blob/6dae6482efa2d235182bf4ad10dbd9483b7d57cd/scvi/train/_trainingplans.py#L602-L606)

**@adamgayoso on `tests/models/test_pyro.py`:** we should comment that this isn't strictly necessary for this particular test case model as it only has global latent variables. In other words the old code worked too.

**@adamgayoso on `tests/models/test_pyro.py`:** will no longer be necessary (see data splitter PR)

**@adamgayoso on `tests/models/test_pyro.py`:** what's the purpose of this in the pyro model as opposed to one level up (as before)?

**@vitkl on `scvi/model/base/_pyromixin.py`:** @adamgayoso do you mean at the very end of training? e.i. after this line? https://github.com/YosefLab/scvi-tools/pull/1059/files#diff-cb30789d40b9630e34b2067718c7d61aba3238123aa1a7ae8852c80846031b6fR272 (272)

**@vitkl on `tests/models/test_pyro.py`:** @adamgayoso AutoNormal guide does not have a single parameter - it has one locs and one scales parameter per variable (and I think AutoNormal not AutoDiagonalNormal has to be used when the model has plates). What are you trying to test with this?

**@adamgayoso on `tests/models/test_pyro.py`:** right there should be 102 variables (for each of loc and scale), 100 for the weight vector, 1 for the sigma from the sample statement and one for the liner bias

**@vitkl on `tests/models/test_pyro.py`:** I extended this model to (optionally) have cell-specific latent variables - that feature needs to be tested, right? See:
```python
def test_pyro_bayesian_train_sample_mixin_with_local():
```

**@vitkl on `tests/models/test_pyro.py`:** This test fails with AutoNormal guide probably because these are 3 separate parameters/tensors

**@vitkl on `scvi/model/base/_pyromixin.py`:** what do you mean?

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** I think you can use that to get the output of the data loader without having to have this for loop and then the break statement.

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** if batch size is none, use the device backed splitter

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** ```suggestion
        training_plan = PyroTrainingPlan(
            pyro_module=self.module, **plan_kwargs
        )
```

The train runner now sets the property for this automatically

**@adamgayoso on `tests/models/test_pyro.py`:** I think what this test was doing was to ensure the guide was properly initialized, otherwise you don't get latent var params for each latent var

**@vitkl on `scvi/model/base/_pyromixin.py`:** `tensor_dict  = next(iter(train_dl))` like this?

**@vitkl on `tests/models/test_pyro.py`:** Not sure I understand what you mean. Do you mean it tests that the number and shape of all latent variable corresponds to the number and shape of guide param? If yes, the code I added in replacement tests that for weight vector: https://github.com/YosefLab/scvi-tools/pull/1059/files#diff-663073fe4ef3cfa8f3fad68a502f760ee33dbb94c3c803c50635f0d63f67ee30R278-R280

**@vitkl on `tests/models/test_pyro.py`:** You mean what is the difference between `list_obs_plate_vars(self)` and `create_plates(self, x, y, ind_x)`?

The latter creates a pyro plate, the former records the name of the minibatch plate such that posterior sampling knows which is the minibatch plate (`"name": "obs_plate"`). Posterior sampling also needs to know which variables belong to that plate (keys of `"sites"` dictionary). The dimensions in `"sites"` dictionary and `"in"` are needed for the automatic autoencoding guide - but not strictly necessary for this PR.

WDYT?

**@vitkl on `scvi/train/_trainingplans.py`:** @adamgayoso I added an option to change lr. It would be inconvenient to write a custom training method just to change lr. WDYT?

**@vitkl:** Interestingly, the last test works but cell2location with full data and non-amortised inference gives an error which I do not quite understand. See HTML attached (can be reproduced by taking this notebook to colab).
[cell2location_analysis_3_scvi_ln_full_data.html.zip](https://github.com/YosefLab/scvi-tools/files/6490759/cell2location_analysis_3_scvi_ln_full_data.html.zip)

UPD: Problem solved (https://github.com/YosefLab/scvi-tools/pull/930/commits/a48d8ff7c1d0280f15bcc835f0f1722dcda6fbd3).

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** we should be able to detect if JIT trace elbo is being used here through the plan kwargs and add the callback accordingly.

I think if you look at the peakvi train method some callbacks are added as an example

https://github.com/YosefLab/scvi-tools/blob/a9da914764d311ff18b4b557b78d9550a3b940af/scvi/model/_peakvi.py#L216-L221

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** ```suggestion
            Minibatch size to use during training. If `None`, no minibatching occurs and all data is copied to device (e.g., GPU).
```

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** we should automatically add `early_stopping_monitor="train_loss_epoch"` (or whatever it gets logged as) to the trainer kwargs, so the early stopping will work by default if user selects True.

Also, should we change the logged name to elbo?

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** why False? it could be None and then we automatically infer it

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** for these docstrings there should be one line description with period and then a line break and an empty line and then you can have a paragraph

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** use same language as other functions.

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** not sure this is proper formatting (you can see numpydoc to check)

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** not sure this is proper formatting. You can see the docs build as one of the PR checks; though, you need to add these classes to the docs.

**@adamgayoso on `scvi/train/_trainingplans.py`:** ```suggestion
            optim_kwargs["lr"] if "lr" in optim_kwargs.keys() else 1e-3
```

do you need to make a list?

**@adamgayoso on `scvi/train/_trainingplans.py`:** seems reasonable to me.

**@adamgayoso on `scvi/train/_trainingplans.py`:** also I think you can just do `optim_kwargs.update({"lr": 1e-3})`

**@adamgayoso on `scvi/train/_trainingplans.py`:** same use of `.update()` here.

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** it seems like user can supply a dict in the form `{"means": np.mean, "std": np.std}` so users can get different summary stats? and if none is supplied you give this?

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** needs to be empty line above this one
```suggestion

        Also device agnostic.
```

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** use_gpu should be `None` everywhere

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** use common use_gpu language

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** not fully documented, will be helpful to have

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** numpydoc has a notes section that I believe goes after Returns

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** for full batch, this will copy yet again to GPU, can't you `tensor_dict` without redfining it because it's defined in the previous loop?

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** (and subsequently, the already defined args and kwargs in scope)

**@vitkl on `scvi/model/base/_pyromixin.py`:** @adamgayoso where is validation loss logged?

Yes, I think would be good to rename that to "train_elbo_epoch"/"validation_elbo_epoch"

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** well we don't actually do any validation loop with Pyro, I wasn't sure how to exactly in a universal way. Is it just `evaulate_loss`? And how does that work for regular black box VI? if there are no variational parameters for the val set?

**@vitkl on `scvi/model/base/_pyromixin.py`:** I think you can just save ELBO loss like this:
```python
validation_elbo = svi.evaluate_loss(*validation_args, **validation_kwargs)
```

**@adamgayoso on `tests/models/test_pyro.py`:** no I mean like why do you need this specific static method where the comment is?

**@adamgayoso on `tests/models/test_pyro.py`:** going back to previous point... why is this necessary?, why not define the static method here instead?

**@adamgayoso on `tests/models/test_pyro.py`:** on a different note, should `list_obs_plate_vars(self)` be one level up in the `PyroBaseModuleClass` and just do like

```
def list_obs_plate_vars(self):
    pass
```

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** wrote in a different comment, but this could very well be in self.module

**@vitkl on `scvi/model/base/_pyromixin.py`:** I think it is easier to keep track of plate-related things in pyro model class. `self.module` can often be general for many similar models.

**@vitkl on `scvi/model/base/_pyromixin.py`:** @adamgayoso Would it hurt to always do this callback? (see what I added in https://github.com/YosefLab/scvi-tools/pull/1059/commits/cb3cae91fc6bab18b67b193520decbc8f526aeb6)

**@vitkl on `scvi/model/base/_pyromixin.py`:** Actually the callback does not work. I probably do not understand how to get dataloader from DataSplitter.

```python
========================================================================= short test summary info ==========================================================================
FAILED tests/models/test_pyro.py::test_pyro_bayesian_train_sample_mixin - AttributeError: 'DataSplitter' object has no attribute 'train_idx'
FAILED tests/models/test_pyro.py::test_pyro_bayesian_train_sample_mixin_full_data - AttributeError: 'DeviceBackedDataSplitter' object has no attribute 'train_tensor_dict'
FAILED tests/models/test_pyro.py::test_pyro_bayesian_train_sample_mixin_with_local - AttributeError: 'DataSplitter' object has no attribute 'train_idx'
FAILED tests/models/test_pyro.py::test …

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** yeah this is fine, just need to add `datasplitter.setup()` before trying to get the train data loadeer. Subsequent calls to setup are a no-op so this is fine.

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** uncomment, run `data_splitter.setup()` before this block of code

**@vitkl on `tests/models/test_pyro.py`:** @adamgayoso what do you think about this solution?
https://github.com/YosefLab/scvi-tools/pull/1059/commits/08dbe1f8c27073838343c79e70635ac3048f3f38

**@vitkl:** Accidentally merged pyro-cell2location and reverted that.

**@vitkl on `tests/models/test_pyro.py`:** This is necessary to add even in those tests because the model now has ind_x argument

**@vitkl on `tests/models/test_pyro.py`:** We discussed this on slack - because it is easier to keep model-specific code in pyro model class - that way scVI module class can be reused for multiple similar models.

**@vitkl on `scvi/model/base/_pyromixin.py`:** @adamgayoso could you please point where these classes should be added to docs? I don't seem to be able to find it.

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** ```suggestion
        See :func:`~scvi.module.base.PyroBaseModuleClass.list_obs_plate_vars` for details of the variables it should contain.
```

**@adamgayoso on `scvi/train/_trainingplans.py`:** ```suggestion
        Keyword arguments for default optimiser :class:`pyro.optim.ClippedAdam`.
```

**@adamgayoso on `scvi/train/_trainingplans.py`:** what if user passes in an optim that doesn't take clip norm? shouldn't this check first if lr and clip norm are in the signature of the optim init?

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** ```suggestion
        Note for developers: requires overwritten :func:`~scvi.module.base.PyroBaseModuleClass.list_obs_plate_vars` method.
```

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** ```suggestion
        This dictionary can be returned by model class method `self.module.model.list_obs_plate_vars()`
```

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** ```suggestion
```

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** let's use batch_size like here:

https://github.com/YosefLab/scvi-tools/blob/9fcda8f8c3bea9007e06403fa066607d41c6aad6/scvi/model/base/_vaemixin.py#L22

Default is None, and pulls from our global settings config.

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** let's add the return type here

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** instead of sample_kwargs, can we just enumerate the parameters here? Users won't go looking at a private method and it doesn't seem like many params?

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** ```suggestion
        summary_fun: Optional[Dict[str, Callable]] = None,
```
you might need to import Dict and Callable from typing

**@adamgayoso on `scvi/module/base/_base_module.py`:** I think this should be fine

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** ```suggestion
```
No empty space in all docstrings

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** ```suggestion
```
Same here, no empty lines

**@adamgayoso on `scvi/model/base/_pyromixin.py`:** no empty lines again

**@vitkl:** Sorry for the accidental merge again, I don't get why this merge happened. I am trying to merge pyro-mixin into pyro-cell2location branch using GitHub pull request web interface. For some reason, that seems to create a merge commit from pyro-cell2location into pyro-mixin.

UPD: fixed now

**@vitkl on `scvi/train/_trainingplans.py`:** optim_kwargs are only used for default optimiser - I modified the docs

**@vitkl:** @adamgayoso after talking to @martinjankowiak I think the default optimiser should be Adam, not ClippedAdam. I can change that. Should I modify this branch/PR or create a new one?

## #1064: ignore configure_optimizers warning
**PR:** #1064 | **Last activity:** 2024-08-27T17:33:04Z
**State:** merged | **Author:** @mjayasur | **Comments:** 3 | **Created:** 2021-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1064

closes #1057

**@wukathy (review, approved):** lgtm

**@adamgayoso on `scvi/train/_trainer.py`:** let's only filter it if the model passed to fit is an instance of:

https://github.com/YosefLab/scvi-tools/blob/a9da914764d311ff18b4b557b78d9550a3b940af/scvi/train/_trainingplans.py#L581

See the pylit API here, model should be the first arg.

https://pytorch-lightning.readthedocs.io/en/latest/common/trainer.html#fit

**@adamgayoso on `scvi/train/_trainer.py`:** import needs to be fixed :)

## #1066: Adding ability to change doublet ratios
**PR:** #1066 | **Last activity:** 2024-08-27T17:32:47Z
**State:** merged | **Author:** @njbernstein | **Comments:** 3 | **Created:** 2021-05-18 | **URL:** https://github.com/scverse/scvi-tools/pull/1066

Also changing soft argument to have correct functionality

**@adamgayoso on `scvi/external/solo/_model.py`:** need documentation for this parameter

**@adamgayoso (review, changes requested):** thanks! small change needed. Also could you add a note to the release notes?

https://github.com/YosefLab/scvi-tools/blob/master/docs/release_notes/v0.11.0.rst

**@njbernstein on `scvi/external/solo/_model.py`:** Done

## #1061: use data modules for splitters
**PR:** #1061 | **Last activity:** 2024-08-27T17:32:34Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 3 | **Created:** 2021-05-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1061

Fixes #1050
Fixes #1058

This also adds a device-backed data splitter, which will be useful for training pyro models on a GPU using SVI.

However, it creates breaking changes for devs

1. No need to call the data splitter anymore (though I assume most have been using our mixin)
2. No need to give the training plans the number of training observations, now we can set it using the property.

**@galenxing on `scvi/model/_scanvi.py`:** Do we need to have these calls if setup() is already called in TrainRunner?

**@adamgayoso on `scvi/model/_scanvi.py`:** It doesn't do anything after the first time it's called (is passed over), and it's more necessary to call here as it sets the `train_idx` attribute.

**@galenxing (review, approved):** lgtm!

## #1060: Add DestVI to references
**PR:** #1060 | **Last activity:** 2024-08-27T17:32:34Z
**State:** merged | **Author:** @romain-lopez | **Comments:** 0 | **Created:** 2021-05-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1060

## #1045: Faster NB LL computation if data is known to be sparse
**PR:** #1045 | **Last activity:** 2024-08-27T17:32:18Z
**State:** merged | **Author:** @wukathy | **Comments:** 4 | **Created:** 2021-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/1045

first try

**@adamgayoso on `scvi/distributions/_negative_binomial.py`:** compute the mask once, store in a variable

**@adamgayoso on `scvi/distributions/_negative_binomial.py`:** ```suggestion
```

**@adamgayoso on `scvi/distributions/_negative_binomial.py`:** this is shared for zero and nonzero

**@adamgayoso on `scvi/distributions/_negative_binomial.py`:** need to mask `mu`, `log_theta_mu_eps` with the nonzero mask.

the term `torch.lgamma(nonzero_x + theta)` might be trickier because theta has not been previously broadcast. Right here its shape is [1, n_genes], and the shape of nonzero_x will be a 1d tensor with all nonzero terms. So maybe theta should be initially broadcast (see Pyro code)

## #1053: add warning if current device and train device mismatch
**PR:** #1053 | **Last activity:** 2024-08-27T17:32:08Z
**State:** merged | **Author:** @galenxing | **Comments:** 1 | **Created:** 2021-05-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1053

fixes #1048

**@adamgayoso (review, approved):** LGTM!

## #1054: Pytorch lightning 1.3 fixes
**PR:** #1054 | **Last activity:** 2024-08-27T17:32:07Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 1 | **Created:** 2021-05-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1054

Fixes #1049
Fixes #994

**@galenxing (review, commented):** LGTM

## #1043: De delta eps
**PR:** #1043 | **Last activity:** 2024-08-27T17:01:17Z
**State:** merged | **Author:** @PierreBoyeau | **Comments:** 14 | **Created:** 2021-04-26 | **URL:** https://github.com/scverse/scvi-tools/pull/1043

Fixes #1042

**@adamgayoso on `scvi/utils/_differential.py`:** Typing should be a Union of float and None

**@adamgayoso on `scvi/utils/_differential.py`:** can delta and epsilon be added to the dataframe users see?

**@adamgayoso on `scvi/utils/_differential.py`:** maybe should make this percentile an argument with default value

**@PierreBoyeau on `scvi/utils/_differential.py`:** Do you think this should be a parameter in `get_bayes_factors`? I replaced this default value in `estimate_pseudocounts_offset` but not in get_bayes_factors yet

**@PierreBoyeau:** I renamed `eps` to `pseudocounts`, because I think that the `eps`  function for BF computation is different from the one would use as pseudocounts.
In the latter case, the objective is to zero out gene expression differences that come from softmax artifacts.

**@adamgayoso on `scvi/utils/_differential.py`:** ```suggestion
            (LFC case). If the provided value is `None`, then a proper threshold is determined
            from the distribution of LFCs accross genes.
```

**@adamgayoso on `scvi/utils/_differential.py`:** ```suggestion
    """
    Determines pseudocount offset.

    This shrinks LFCs asssociated with non-expressed genes to zero.
```

**@adamgayoso on `scvi/utils/_differential.py`:** raise errors

**@adamgayoso on `tests/core/test_differential.py`:** raise error

**@adamgayoso on `tests/core/test_differential.py`:** raise error

**@adamgayoso on `scvi/utils/_differential.py`:** ```suggestion
    """
    Computes a threshold LFC value based on means of LFCs.
```

**@adamgayoso on `scvi/utils/_differential.py`:** ```suggestion
```

**@adamgayoso on `scvi/utils/_differential.py`:** this should use `get_from_registry` the "X" key because X can be in several places.

**@adamgayoso on `tests/core/test_differential.py`:** typo

## #1046: Update README.md
**PR:** #1046 | **Last activity:** 2024-08-27T17:01:00Z
**State:** merged | **Author:** @talashuach | **Comments:** 0 | **Created:** 2021-05-03 | **URL:** https://github.com/scverse/scvi-tools/pull/1046

update with link to PeakVI preprint

## #1041: De string queries
**PR:** #1041 | **Last activity:** 2024-08-27T17:00:50Z
**State:** merged | **Author:** @PierreBoyeau | **Comments:** 10 | **Created:** 2021-04-26 | **URL:** https://github.com/scverse/scvi-tools/pull/1041

Fixes #1040

**@adamgayoso on `scvi/model/base/_utils.py`:** remove space

**@adamgayoso (review, changes requested):** We need to change the docstring in rnamixin, totalvi de function and I think peakvi.

**@adamgayoso on `scvi/_docs.py`:** ```suggestion
    `idx1` and `idx2` can be used as an alternative to the AnnData keys.
    Custom identifier for `group1` that can be of three sorts: (1) a boolean mask,
    (2) indices, or (3) a string. If it is a string, then it will query indices that
    verifies conditions on `adata.obs`, as described in :func:`~pandas.DataFrame.query`
    If `idx1` is not `None`, this option overrides `group1`
```

**@adamgayoso on `scvi/_docs.py`:** ```suggestion
    properties as `idx1`.
```

**@adamgayoso on `scvi/model/base/_utils.py`:** typing for anndata

**@adamgayoso on `scvi/model/base/_utils.py`:** ```suggestion
def _prepare_obs(
```

**@adamgayoso on `scvi/model/base/_utils.py`:** better description so we don't forget

**@adamgayoso on `scvi/model/base/_utils.py`:** ```suggestion
        obs_col, group1, group2 = _prepare_obs(idx1, idx2, adata)
```

**@adamgayoso on `tests/core/test_differential.py`:** ```suggestion
from scvi.model.base._utils import _prepare_obs
```

**@adamgayoso on `tests/core/test_differential.py`:** ```suggestion
    obs_col, group1, _, = _prepare_obs(
```

## #1037: Custom activation functions for Encoder
**PR:** #1037 | **Last activity:** 2024-08-27T17:00:45Z
**State:** merged | **Author:** @PierreBoyeau | **Comments:** 6 | **Created:** 2021-04-25 | **URL:** https://github.com/scverse/scvi-tools/pull/1037

FIxes #1039

**@adamgayoso on `scvi/nn/_base_components.py`:** ```suggestion
        q_v = self.var_activation(self.var_encoder(q)) + self.var_eps
```

**@adamgayoso on `scvi/nn/_base_components.py`:** ```suggestion
        var_activation: Optional[Callable] = torch.exp,
```

**@adamgayoso on `tests/models/test_models.py`:** the SCVI class would need this option which would get passed to the encoder

**@adamgayoso on `scvi/module/_vae.py`:** need an entry in the docstring for this

**@adamgayoso on `scvi/module/_vae.py`:** Actually let's make this None, and use torch.exp if None. Be sure to add in docstring, If `None`, defaults to :func:`~torch.exp`.

**@PierreBoyeau on `scvi/module/_vae.py`:** Done!

## #1030: Fix bug missing items() call in loop for extending categorical covariates on transfer anndata setup
**PR:** #1030 | **Last activity:** 2024-08-27T17:00:27Z
**State:** merged | **Author:** @morris-frank | **Comments:** 2 | **Created:** 2021-04-16 | **URL:** https://github.com/scverse/scvi-tools/pull/1030

Hey,

There was a missing items call for Looping over the extra categories dictionary.

**@adamgayoso:** Thank you for this! I suppose we aren't properly testing this. Would you be able to add a test? If not we'll get to it eventually.

**@adamgayoso on `tests/dataset/test_anndata.py`:** ```suggestion
    assert bdata.uns["_scvi"]["extra_categoricals"]["mappings"]["cat1"][-1] == 6
```

## #1033: fix marginal computation
**PR:** #1033 | **Last activity:** 2024-08-27T17:00:26Z
**State:** merged | **Author:** @PierreBoyeau | **Comments:** 1 | **Created:** 2021-04-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1033

#1032

**@adamgayoso:** Thanks @PierreBoyeau. Can you add a note to the release notes? v0.10? I just checked and this bug was introduced in the 0.9.X releases, so you should mention that there.

## #1034: totalVI empirical prior default
**PR:** #1034 | **Last activity:** 2024-08-27T17:00:24Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2021-04-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1034

Fixes #1007

## #1028: Update README.md
**PR:** #1028 | **Last activity:** 2024-08-27T16:34:37Z
**State:** merged | **Author:** @romain-lopez | **Comments:** 0 | **Created:** 2021-04-14 | **URL:** https://github.com/scverse/scvi-tools/pull/1028

typo on DestVI's name

## #1013: track metrics when epoch or step not in metrics
**PR:** #1013 | **Last activity:** 2024-08-27T16:34:21Z
**State:** merged | **Author:** @galenxing | **Comments:** 0 | **Created:** 2021-04-01 | **URL:** https://github.com/scverse/scvi-tools/pull/1013

## #1025: if scanvi was pretrained, follow old heuristic
**PR:** #1025 | **Last activity:** 2024-08-27T16:34:12Z
**State:** merged | **Author:** @galenxing | **Comments:** 0 | **Created:** 2021-04-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1025

fixes #1010

## #1021: Change logger warnings to python warnings
**PR:** #1021 | **Last activity:** 2024-08-27T16:33:53Z
**State:** merged | **Author:** @wukathy | **Comments:** 1 | **Created:** 2021-04-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1021

**@mjayasur (review, approved):** lgtm

## #1024: Fix SaveBestState warning on first epoch
**PR:** #1024 | **Last activity:** 2024-08-27T16:33:51Z
**State:** merged | **Author:** @talashuach | **Comments:** 1 | **Created:** 2021-04-12 | **URL:** https://github.com/scverse/scvi-tools/pull/1024

SaveBestState callback prints a warning on the first epoch since `current` is None at that point. Fixed to check only after the first epoch.

**@adamgayoso (review, approved):** LGTM

## #1023: peakvi notebook
**PR:** #1023 | **Last activity:** 2024-08-27T16:33:40Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2021-04-09 | **URL:** https://github.com/scverse/scvi-tools/pull/1023

## #1009: solo enhancements
**PR:** #1009 | **Last activity:** 2024-08-27T16:33:32Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 3 | **Created:** 2021-03-28 | **URL:** https://github.com/scverse/scvi-tools/pull/1009

Fixes #1008

**@njbernstein on `scvi/external/solo/_model.py`:** @adamgayoso why did you remove this?

**@njbernstein on `scvi/external/solo/_model.py`:** Finally getting back to work on things. So hopefully I can get that tutorial out soon

**@njbernstein on `scvi/external/solo/_model.py`:** ahh I see. shouldn't this be `if not soft`?

## #1017: support for backed anndata
**PR:** #1017 | **Last activity:** 2024-08-27T16:33:18Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2021-04-06 | **URL:** https://github.com/scverse/scvi-tools/pull/1017

## #1019: Peakvi staging
**PR:** #1019 | **Last activity:** 2024-08-27T16:33:16Z
**State:** merged | **Author:** @talashuach | **Comments:** 1 | **Created:** 2021-04-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1019

Some minor fixes and improvements to PeakVI

**@adamgayoso (review, approved):** LGTM, but can you add a note to the release notes? In docs directory

## #1016: changes numpy.array() on tensors to .numpy()
**PR:** #1016 | **Last activity:** 2024-08-27T16:33:04Z
**State:** merged | **Author:** @mjayasur | **Comments:** 1 | **Created:** 2021-04-05 | **URL:** https://github.com/scverse/scvi-tools/pull/1016

close #1015

**@wukathy (review, approved):** lgtm

## #1005: Tutorial links
**PR:** #1005 | **Last activity:** 2024-08-27T16:32:42Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2021-03-23 | **URL:** https://github.com/scverse/scvi-tools/pull/1005

This adds versions to the URLs of the notebook colab badges and links, so that if you go to an older version of the docs, the link will take you to a tagged link on the tutorials repo.

Closes #987

## #1011: add destVI to the codebase
**PR:** #1011 | **Last activity:** 2024-08-27T16:32:35Z
**State:** merged | **Author:** @romain-lopez | **Comments:** 64 | **Created:** 2021-03-31 | **URL:** https://github.com/scverse/scvi-tools/pull/1011

closes #1012

**@romain-lopez:** @adamgayoso
I'd like to merge this to master in the coming days and then make my reproducibility repo off of some master commit. Would you like to review this? Feedback is more than welcome!

**@adamgayoso on `scvi/model/_condscvi.py`:** flagging because I think some are incorrect/out of order

**@adamgayoso on `scvi/model/_condscvi.py`:** I'm not sure if `.numpy()` at end is cheaper than construction like this.

**@romain-lopez:** Missing the readme change at least

**@adamgayoso on `scvi/module/_vaec.py`:** just double checking that providing this weighting by cell type is necessary

**@adamgayoso on `scvi/external/stereoscope/_model.py`:** shouldn't this take anndata as input?

**@adamgayoso on `scvi/external/stereoscope/_module.py`:** why are we adding these functions to stereoscope?

**@adamgayoso on `scvi/model/_destvi.py`:** anndata as input?

**@adamgayoso on `scvi/external/stereoscope/_model.py`:** You can also just give it an `indices` argument, which would be indices to get from anndata (or argument to data loader)

**@adamgayoso on `scvi/model/_condscvi.py`:** check docstring here again

**@adamgayoso on `scvi/module/_mrdeconv.py`:** flag not stereoscope

**@adamgayoso on `scvi/model/_condscvi.py`:** it would be nice if this allowed using the registered string labels

**@adamgayoso on `scvi/model/_condscvi.py`:** you can use `self.scvi_setup_dict` here

**@adamgayoso on `scvi/model/_destvi.py`:** this function should be more like `get_latent_representation`, it should make an anndataloader, get the outputs of inference, and take gamma from there.

I know it's a bit wasteful because you're creating tensors you don't want in generative, but this code is a little hacky if `dataset` happens to be large and sparse.

**@adamgayoso on `scvi/module/_mrdeconv.py`:** not documented

**@adamgayoso on `scvi/model/_condscvi.py`:** batch size parameter is not being used here, should be

`batch_size=batch_size if batch_size is not None else settings.batch_size`

**@adamgayoso on `scvi/model/_destvi.py`:** it looks like the order of the state dict matters. I know most people won't use this init, but it should be better captured that the order matters.

**@adamgayoso on `scvi/model/_destvi.py`:** a lot of these things aren't documented.

**@adamgayoso on `scvi/model/_destvi.py`:** should again look more like `get_latent_representation()`, use anndata loader, batch size, validate anndata

**@adamgayoso on `scvi/module/_mrdeconv.py`:** if not using both or proportion, then this could create upstream issues for the model function if you're pasing in a dataset object,

**@adamgayoso on `scvi/model/_destvi.py`:** ah I see this now, if user passes in a dataset argument you should raise a warning here that it's not being used.

**@adamgayoso on `scvi/model/_destvi.py`:** validate anndata, make anndata loader, extract tensors and call module function

**@adamgayoso on `scvi/module/_mrdeconv.py`:** typo

**@adamgayoso on `scvi/model/_destvi.py`:** or a different data structure

**@adamgayoso on `scvi/model/_destvi.py`:** or just extract out of the data loader manually the tensors and call the module function.

**@romain-lopez on `scvi/module/_vaec.py`:** yeah, I need this for rare cell types

**@romain-lopez on `scvi/external/stereoscope/_module.py`:** I need those for the benchmarking in my paper. If it's too hacky I can just create another class in my reproducibility repo on top of scVI

**@romain-lopez on `scvi/model/_destvi.py`:** that won't really work, because for a given spot you can ask what is the expression of several cell type. y is not in the anndata

**@romain-lopez on `scvi/model/_destvi.py`:** I may be able to do something intermediate where x and ind_x is from the anndata, but y is numpy. Not sure yet how crucial it's to make the software easier to use

**@romain-lopez on `scvi/model/_condscvi.py`:** yeah but the point somehow is to generate for different cell types from the same latent value. Not sure I actually use this anymore even in the paper

**@romain-lopez on `scvi/model/_destvi.py`:** it's less hacky like this agreed

**@romain-lopez on `scvi/model/_condscvi.py`:** deleted this

**@romain-lopez on `scvi/external/stereoscope/_model.py`:** yes I did that, it's cleaner and should be enough!

**@romain-lopez on `scvi/external/stereoscope/_module.py`:** simplified the function, and it's a very minor addition of code now

**@romain-lopez on `scvi/model/_destvi.py`:** done, looks better thanks!

**@romain-lopez:** Thanks @adamgayoso, took a pass on this! take your time. It shouldn't be far now!

**@adamgayoso on `scvi/model/_destvi.py`:** we need to change this in the codebase... all cases of this should be user warning that model isn't trained.

**@adamgayoso on `scvi/model/_destvi.py`:** flag

**@adamgayoso on `scvi/model/_destvi.py`:** typing

**@adamgayoso on `scvi/model/_destvi.py`:** y shouldn't be an int, it should be `cell_type: str` and you use the cell type mapping to get the correct int automatically, same for stereoscope

**@adamgayoso on `scvi/model/_destvi.py`:** the module level function can take the int, however

**@adamgayoso on `scvi/external/stereoscope/_model.py`:** see comment on destvi version of this function

**@adamgayoso on `scvi/model/_destvi.py`:** docstring too

**@adamgayoso on `scvi/model/_destvi.py`:** see other comment, this should be a user warning. Honestly it might even make sense to write a global util, but for now just a warning and we can correct later.

**@adamgayoso on `scvi/model/_destvi.py`:** you should see if it's better to call .numpy() instead of this and correct everywhere,

**@adamgayoso on `scvi/model/_destvi.py`:** 1.0, just for consistency.

**@adamgayoso on `scvi/module/_mrdeconv.py`:** shouldn't this be None?

**@adamgayoso on `scvi/model/_destvi.py`:** should this function even accept anndata input? What if you put a new anndata without the indices registered (held out data) it doesn't make sense right? Can it just use self.adata?

**@adamgayoso on `scvi/model/_destvi.py`:** if it doesn't take anndata, it should take indices and batch size like `get_latent_representation` so you can get scale for ct for a subset of self.adata based on indices.

**@adamgayoso on `scvi/model/_destvi.py`:** return type is incorrect

**@adamgayoso on `scvi/model/_destvi.py`:** I also am not a fan of the return type of this function. I think it should by default return a dictionary of pandas dataframes, each key being a celltype. Optionally, you can have `return_numpy`

**@adamgayoso on `scvi/model/_destvi.py`:** add a paragraph in the middle explaining that most users will initialize using from rna model (see stereoscope docstring)

**@adamgayoso on `scvi/model/_destvi.py`:** couldn't the vamp prior be an option of from rna model to reduce that vamp prior liine of code?

**@romain-lopez on `scvi/model/_destvi.py`:** This is done for the VAEMixin like this, should we change this as well?

**@romain-lopez on `scvi/model/_destvi.py`:** yeah its a good point

**@romain-lopez on `scvi/model/_destvi.py`:** yes good idea

**@romain-lopez on `scvi/model/_destvi.py`:** this can probably be investigated later

**@adamgayoso on `scvi/model/_destvi.py`:** `Union[np.ndarray, Dict[str, pd.DataFrame]`

**@adamgayoso on `scvi/model/_destvi.py`:** use if else, don't create res dict if return numpy

**@adamgayoso on `scvi/model/_destvi.py`:** label should be first positional argument, indices should have a None default

**@adamgayoso on `scvi/external/stereoscope/_model.py`:** I'm not sure how to use this function from the docstring. An examples section in the docstring might help.

**@adamgayoso on `scvi/model/_destvi.py`:** warnings warn, not logger warning here

**@adamgayoso on `scvi/model/_destvi.py`:** you could expose the early stopping args here if it makes sense for this model

**@romain-lopez on `scvi/model/_destvi.py`:** this doesn't here

## #1006: deprecate VAEC
**PR:** #1006 | **Last activity:** 2024-08-27T16:32:06Z
**State:** merged | **Author:** @mjayasur | **Comments:** 1 | **Created:** 2021-03-25 | **URL:** https://github.com/scverse/scvi-tools/pull/1006

close #1003

**@adamgayoso (review, approved):** LGTM

## #1004: cell assign tutorial
**PR:** #1004 | **Last activity:** 2024-08-27T16:31:57Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2021-03-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1004

## #1002: Test Python 3.9
**PR:** #1002 | **Last activity:** 2024-08-27T16:04:49Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 1 | **Created:** 2021-03-17 | **URL:** https://github.com/scverse/scvi-tools/pull/1002

**@galenxing (review, approved):** LGTM

## #1001: convenience wrapper of torch.set_num_threads
**PR:** #1001 | **Last activity:** 2024-08-27T16:04:06Z
**State:** merged | **Author:** @mjayasur | **Comments:** 2 | **Created:** 2021-03-11 | **URL:** https://github.com/scverse/scvi-tools/pull/1001

resolve #1000

**@adamgayoso on `scvi/_settings.py`:** `num_threads` needs to be a property with a setter, the setter runs num threads, you can default the property to return None?

**@adamgayoso (review, changes requested):** LGTM, but can you add an example to the docstring in the init?

## #2809: docs: add census tutorial to index
**PR:** #2809 | **Last activity:** 2024-08-26T18:01:59Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-24 | **URL:** https://github.com/scverse/scvi-tools/pull/2809

## #1070: Revert "add warning if current device and train device mismatch"
**PR:** #1070 | **Last activity:** 2024-08-24T00:01:23Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 1 | **Created:** 2021-05-19 | **URL:** https://github.com/scverse/scvi-tools/pull/1070

Reverts YosefLab/scvi-tools#1053

**@galenxing (review, approved):** lgtm!

## #1071: Pyro logging elbo
**PR:** #1071 | **Last activity:** 2024-08-23T15:01:14Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2021-05-20 | **URL:** https://github.com/scverse/scvi-tools/pull/1071

## #1072: fix transform batch for models that encode covs
**PR:** #1072 | **Last activity:** 2024-08-23T06:01:26Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 1 | **Created:** 2021-05-24 | **URL:** https://github.com/scverse/scvi-tools/pull/1072

The way it's implemented right now transforms the batch before it goes through the encoder, which affects totalVI by default.

The desired behavior is to change only before decoding. This bug started with the 0.9 release (pytorch lightning move).

**@galenxing (review, changes requested):** Just need to remove `transform_batch` as a param to inference in totalvae and vae, but otherwise lgtm!

## #2807: build: remove torchmetrics upperbound
**PR:** #2807 | **Last activity:** 2024-08-22T21:02:37Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-24 | **URL:** https://github.com/scverse/scvi-tools/pull/2807

closes #2803

## #1074: modify DE results dataframe to have columns "group1" and "group2" in addition to "comparison"
**PR:** #1074 | **Last activity:** 2024-08-22T15:34:54Z
**State:** merged | **Author:** @Munfred | **Comments:** 5 | **Created:** 2021-05-26 | **URL:** https://github.com/scverse/scvi-tools/pull/1074

I often work with big dataframes of concatenated DE results among arbitrary groups, and so I like to have the names of the group1 and group2 labels in separate columns, instead of joined by a " vs " string, eg `Endothelial vs Fibroblast`.

So I often end up doing:
```
de_df['group1']=de_df['comparison'].str.split('vs', expand=True)[0]
de_df['group2']=de_df['comparison'].str.split('vs', expand=True)[1]
```
 I made a small change so that the de_df result is now in this format already, for example the output from the api_overview tutorial would be:

```
de_df = model.differential_expression(
    groupby="cell_type",
    group1="Endothelial",
    group2="Fibroblast"
)
de_df.head()

Out[16]:
        proba_de  proba_not_de  ...       group1      group2
ABTB2     0.9646        0.0354  ...  Endothelial  Fibroblast
DANT2     0.9642        0.0358  ...  Endothelial  Fibroblast
TMBIM4    0.9640        0.0360  ...  Endothelial  Fibroblast
LRRTM3    0.9640        0.0360  ...  Endothelial  Fibroblast
CLDN5     0.9638        0.0362  ...  Endothelial  Fibroblast
```

I implemented this as a breaking change, however if it is preferable I can instead make it an additional argument with the default as the old behavior.

**@adamgayoso:** We were actually meaning to do this. Can we maybe for now keep both? Then if we keep both we can add a deprecation message or just keep both because it's just one column

**@adamgayoso on `scvi/model/base/_utils.py`:** ```suggestion
            res["comparison"] = "{} vs {}".format(g1, g2)
            res["group1"] = g1
```

**@Munfred:** Keeping both seems like a good idea for now, but shouldn't it be two new columns? `res["group1"] = g1` and `res["group2"] = g2`

**@adamgayoso:** > Keeping both seems like a good idea for now, but shouldn't it be two new columns? res["group1"] = g1 and res["group2"] = g2

Yes! my change didn't affect your addition of g2, you don't have to accept my change if you just want to do it yourself.

**@Munfred:** Ah! My bad thanks!

## #1076: adding ability to get scores for simulated doublets
**PR:** #1076 | **Last activity:** 2024-08-22T15:29:00Z
**State:** merged | **Author:** @njbernstein | **Comments:** 9 | **Created:** 2021-05-26 | **URL:** https://github.com/scverse/scvi-tools/pull/1076

**@adamgayoso on `scvi/external/solo/_model.py`:** ```suggestion
        self, soft: bool = True, include_simulated_doublets: bool = False
```

**@adamgayoso on `scvi/external/solo/_model.py`:** ```suggestion
        mask = label == "singlet" if not include_simulated_doublets else slice(None)
```

**@adamgayoso on `scvi/external/solo/_model.py`:** ```suggestion
        preds = y_pred[mask]
```

**@adamgayoso on `scvi/external/solo/_model.py`:** also need to use mask and not singlet mask in line 373 in pandas df creation

**@adamgayoso on `scvi/external/solo/_model.py`:** rename as above

**@adamgayoso (review, changes requested):** Just a few chages, looks great though!

**@adamgayoso on `scvi/external/solo/_model.py`:** ```suggestion
        self, soft: bool = True, include_simulated_doublets: bool = False
```
Default should be false right? I don't think most users care to see the sim doubs?

**@njbernstein on `scvi/external/solo/_model.py`:** yup!

**@adamgayoso (review, approved):** LGTM!

## #1078: classifier kwargs and fix adata option for solo
**PR:** #1078 | **Last activity:** 2024-08-22T15:25:26Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 2 | **Created:** 2021-05-26 | **URL:** https://github.com/scverse/scvi-tools/pull/1078

Fixes #1077

Fixes an issue where `get_latent_library_size` returned samples on the log scale but mean on the linear scale

**@njbernstein:** @adamgayoso
I think something went wrong here as the in silico doublets library size is orders of magnitude larger from the experimental data library size. Looks like the in silico doublets library size isn't getting logged perhaps?
![image](https://user-images.githubusercontent.com/6864886/119889594-9e751f80-beeb-11eb-816e-879d07986f2d.png)

**@njbernstein:** If manually check that seems to be the issue:
```
import seaborn as sns
import pandas as pd
import copy
vae_loaded = vae.load("results/new/results_pbmc_64_16_1_0.01_2/vae", use_gpu=False, adata=scvi_data)
solo = SOLO.from_scvi_model(vae_loaded, doublet_ratio=2, dropout_rate=.2)

values = copy.copy(solo.adata.X[:,-1])
lib_df = pd.DataFrame(values)
lib_df['experimental_data'] = False
lib_df.iloc[:14619, 1] = True
lib_df.iloc[14619:, 0] = np.log(lib_df.iloc[14619:, 0])
lib_df.columns = ['lib_size', 'experimental_data']
sns.boxplot(x='experimental_data', y='lib_size', data=lib_df
```
![image](https://user-images.githubusercontent.com/6864886/119890181-5dc9d600-beec-11eb-8a25-12f89ffefff9.png)

## #1079: fix scANVI max_epochs bug when pretrained
**PR:** #1079 | **Last activity:** 2024-08-22T15:22:12Z
**State:** merged | **Author:** @galenxing | **Comments:** 0 | **Created:** 2021-05-28 | **URL:** https://github.com/scverse/scvi-tools/pull/1079

We have a heuristic for max_epochs if scanvi was pretrained, but the heuristic would overwrite max_epochs the user provided.

## #1082: Update minimum Python version
**PR:** #1082 | **Last activity:** 2024-08-22T15:09:12Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2021-05-31 | **URL:** https://github.com/scverse/scvi-tools/pull/1082

Fixes #1081

## #1085: logging simulated doublets lib size
**PR:** #1085 | **Last activity:** 2024-08-22T15:00:06Z
**State:** merged | **Author:** @njbernstein | **Comments:** 2 | **Created:** 2021-06-01 | **URL:** https://github.com/scverse/scvi-tools/pull/1085

**@njbernstein:** My attempt to fix what i see because of https://github.com/YosefLab/scvi-tools/pull/1078

**@adamgayoso (review, approved):** Thanks for catching that!

## #1090: refactor place where indices are sampled for DE
**PR:** #1090 | **Last activity:** 2024-08-17T09:01:09Z
**State:** merged | **Author:** @PierreBoyeau | **Comments:** 2 | **Created:** 2021-06-15 | **URL:** https://github.com/scverse/scvi-tools/pull/1090

Fixes #1068

**@talashuach (review, approved):** Looks good to me

**@adamgayoso:** Thanks @talashuach

Feel free to merge @PierreBoyeau

## #1091: extend history when train method run multiple times
**PR:** #1091 | **Last activity:** 2024-08-17T00:01:08Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 3 | **Created:** 2021-06-21 | **URL:** https://github.com/scverse/scvi-tools/pull/1091

Fixes #1065

**@galenxing on `scvi/train/_trainrunner.py`:** Let's move the warning message into the if statement, so it only warns if it actually does replace the old history. Also, I'm pretty sure every model has a history_ attribute. It's in the init of BaseModelClass.

**@adamgayoso on `scvi/train/_trainrunner.py`:** ```suggestion
                warnings.warn(
                    "Training history cannot be updated. Replacing old history with new history."
                )
                self.model.history_ = self.trainer.logger.history
```

**@adamgayoso on `scvi/train/_trainrunner.py`:** ```suggestion
            self.model.history_ = self.trainer.logger.history
```

## #2362: Fixes error in get losses functions
**PR:** #2362 | **Last activity:** 2024-07-30T20:04:36Z
**State:** merged | **Author:** @canergen | **Comments:** 7 | **Created:** 2023-12-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2362

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [X] Tests added and passed if fixing a bug or adding a new feature
-   [X] All code checks passed
-   [x] Added type annotations to new arguments/methods/functions
-   [x] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [x] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

**@martinkim0 on `scvi/module/_vae.py`:** Wait so does this mean that this method was not working properly before? Since the default is `n_mc_samples_per_pass=1`

**@martinkim0 on `tests/model/test_scanvi.py`:** Uncomment this line?

**@martinkim0 on `scvi/model/base/_log_likelihood.py`:** Probably best to also use torch operations here since `compute_reconstruction_error` doesn't use numpy. Let me know what you think

**@canergen on `scvi/module/_vae.py`:** Yes but we only use it for DE genes where it's called with n_samples_per_mc of 100 (?). ScANVI wasn't supporting importance weighting in DE beforehand.
ScANVI doesn't work with multiple samples (major work to fix this) and this might be an issue for multi-GPU support (see bug report). If you want to fix this, I have a fix for broadcast labels but then dropped it as also the encoder doesn't support it.

**@canergen on `scvi/model/base/_log_likelihood.py`:** Fine with me. Can you puh those changes?

**@martinkim0:** #2429 needs to be addressed before this

**@canergen:** @ori-kron-wis We can merge this one after fixing the n_samples issue.

## #2918: Last minibatch warning
**PR:** #2918 | **Last activity:** 2024-07-30T20:02:33Z
**State:** closed | **Author:** @canergen | **Comments:** 0 | **Created:** 2024-07-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2918

Warning if last batch to small

## #2896: build: update dockerfile and workflows
**PR:** #2896 | **Last activity:** 2024-07-12T21:49:05Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-07-12 | **URL:** https://github.com/scverse/scvi-tools/pull/2896

## #2873: Backport PR #2872 on branch 1.1.x (release: add date for 1.1.4)
**PR:** #2873 | **Last activity:** 2024-06-30T19:51:48Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2873

## #2847: refactor(data): remove jax usage for data check
**PR:** #2847 | **Last activity:** 2024-06-26T20:54:12Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-06-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2847

## #2692: Add Beta-Binomial distribution for modeling scBS-seq data
**PR:** #2692 | **Last activity:** 2024-06-21T16:09:39Z
**State:** merged | **Author:** @ethanweinberger | **Comments:** 52 | **Created:** 2024-04-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2692

New assays (e.g. snmC-seq) have emerged for measuring DNA methylation using bisulfite sequencing (BS-seq). Due to issues with coverage (i.e., different cytosines are measured for each cell), BS-seq measurements at individual cytosines are often aggregated across larger region features (e.g. gene bodies, enhancers, etc.) before performing computational analyses. Due to observed overdispersion, when modeling these sums of binary cytosine-level measurements, the Beta-Binomial distribution is commonly used ([1](https://genomebiology.biomedcentral.com/articles/10.1186/s13059-021-02329-8), [2](https://openreview.net/forum?id=Mg2DM0F3AY)).

To facilitate prototyping future models of BS-seq data, this PR adds the Beta-Binomial with mean-dispersion parameterization to the scvi-tools collection of distributions.

@martinkim0 @canergen As discussed previously I added the Beta-Binomial distribution to the main `scvi` folder (as opposed to external). Let me know what you'd like to see in terms of testing: because the class is just a thin wrapper around Pyro's Beta-Binomial distribution, I wasn't sure what would be appropriate here.

**@canergen on `scvi/distributions/_constraints.py`:** Can we use here the pytorch distribution constraints.interval?

**@canergen on `scvi/distributions/_beta_binomial.py`:** Alternative here that ensures gradients would be torch.nn.softplus(alpha) + self.eps

**@canergen:** LGTM. Can you add tests for the function using both parametrizations? I left two comments.

**@ethanweinberger on `scvi/distributions/_constraints.py`:** For the $\mu, \gamma$ Beta-Binomial parameterization both parameters lie within the open interval $(0, 1)$ (see https://rpubs.com/cakapourani/beta-binomial for reference). Unfortunately pytorch only provides constraints for closed intervals and half-open intervals, but not fully open intervals.

**@ethanweinberger:** > LGTM. Can you add tests for the function using both parametrizations? I left two comments.

Happy to add tests, but what tests are you thinking specifically? Something like: likelihood values are the same for an $(\alpha, \beta)$ pair and the corresponding $(\mu, \gamma)$ pair?

**@canergen:** I would check that log_probability of both parametrizations is close. It'd be also sufficient though to test the ValueError (set all parameters to None) and param1 (just check that you can sample from the distribution and it has a finite log_probability). I assume both parts of the code are not reached in methylVI.

**@ethanweinberger:** > I would check that log_probability of both parametrizations is close. It'd be also sufficient though to test the ValueError (set all parameters to None) and param1 (just check that you can sample from the distribution and it has a finite log_probability). I assume both parts of the code are not reached in methylVI.

Added tests checking:

1. log_prob of both parameterizations is close, and
2. ValueError is raised if a parameterization is not specified

**@ethanweinberger on `scvi/distributions/_beta_binomial.py`:** I tried out your suggestion here, but the distortion introduced by softplus can lead to pretty large differences in log_prob between the $(\alpha, \beta)$ vs an equivalent $(\mu, \gamma)$ parameterization. I thus chose to leave this as-is unless you have a strong opinion here.

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    r"""``BETA`` Beta binomial distribution.
```
Let's tag this as beta for now.

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    1. (`alpha`, `beta`, `total_counts`) where alpha and beta are the shape parameters of
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion

    2. (`mu`, `gamma`, `total_counts`), which is the one used by methylVI. These
```

**@martinkim0 on `scvi/distributions/_constraints.py`:** Needs typing

**@martinkim0 on `scvi/distributions/_constraints.py`:** Needs typing

**@martinkim0 on `tests/distributions/test_constraints.py`:** nit: call __repr__ here (just for test coverage)

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** This seems fine to me but should ideally be documented, maybe under a `Notes` section in the class docstring.

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** Probably good to specifically reference how this is used, e.g. "Numerical stability constant used for minimum clamping when the second parameterization is specified."

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** Ideally we reference the parent Pyro class here and mention that alpha and beta refer to that parameterization.

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** You can also put this under a `Notes` section in the docstring.

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** Need to override the parent `__repr__` since it uses optional parameters (see #2395)

**@martinkim0 on `tests/distributions/test_beta_binomial.py`:** Would be great to also see a call to `log_prob` with an `x` outside of the distribution's support.

**@martinkim0 on `tests/distributions/test_beta_binomial.py`:** also need to test for `ValueError` when both parameterizations are provided as well as overlaps (e.g. `total_counts`, `beta`, and `gamma` are provided).

**@martinkim0 (review, commented):** Thanks @ethanweinberger, overall this looks great. I left some minor comments and nitpicks regarding documentation, small code changes, and tests.

**@martinkim0:** Forgot to mention in my review: it would also be nice to have a release note under `CHANGELOG.md`. Thanks!

**@ethanweinberger on `tests/distributions/test_beta_binomial.py`:** Added a corresponding test

**@ethanweinberger on `tests/distributions/test_beta_binomial.py`:** Added a corresponding test

**@ethanweinberger on `scvi/distributions/_beta_binomial.py`:** Overridden as done in the distribution classes in `_negative_binomial.py`. I noticed that this piece of code (i.e., the overridden `__repr__`) is repeated in a few distribution classes already- would it be worth factoring this out somewhere?

**@ethanweinberger on `scvi/distributions/_beta_binomial.py`:** Modified the docstring accordingly

**@ethanweinberger on `scvi/distributions/_beta_binomial.py`:** Added additional details as requested

**@ethanweinberger on `scvi/distributions/_constraints.py`:** Done

**@ethanweinberger on `scvi/distributions/_constraints.py`:** Done

**@ethanweinberger on `scvi/distributions/_beta_binomial.py`:** Added a corresponding `Notes` section as requested

**@ethanweinberger:** @martinkim0 just finished addressing your comments. Let me know if there's anything else you'd like from me on this PR

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** Yes, good idea. I had a PR open in the pytorch repo for this, I'll probably revisit it and then we can remove it for our distributions.

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    1. (``alpha``, ``beta``, ``total_counts``) where alpha and beta are the shape parameters of
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    2. (``mu``, ``gamma``, ``total_counts``), which is the one used by methylVI. These
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    In the (``mu``, ``gamma``) parameterization, samples from the beta-binomial are generated
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    Under the hood we use :class:`~pyro.distributions.BetaBinomial` to implement
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
        As in :class:`~pyro.distributions.BetaBinomial`,
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
        As in :class:`~pyro.distributions.BetaBinomial`,
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
        Number of trials. Must be a non-negative integer.
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
        distribution. Must be greater than ``0``.
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
        distribution. Must be greater than ``0``.
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
        Mean of the distribution. Must be within the interval ``(0, 1)``.
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
        Dispersion. Must be within the interval ``(0, 1)``.
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
        Raise ``ValueError`` if arguments do not match the constraints.
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    the Beta-Binomial distribution. Thus, when the user specifies a (``mu``, ``gamma``)
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    parameterization, we must convert to the (``alpha``, ``beta``) parameterization
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    stability issues sometimes cause ``alpha`` or ``beta`` to be equal to (exactly) zero.
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    This is not allowed (``alpha`` and ``beta`` must be strictly greater than 0), so we clamp these
```

**@martinkim0 on `scvi/distributions/_beta_binomial.py`:** ```suggestion
    values to be greater than a small constant ``eps``.
```

**@martinkim0 on `scvi/distributions/_constraints.py`:** ```suggestion
    """Constrain to a real interval ``(lower_bound, upper_bound)``"""
```

**@martinkim0 (review, approved):** Thanks for addressing the comments! I added a couple of changes for formatting of the docstrings.

I think this is ready to merge once tests + docs pass.

## #2629: chore(test): add pre batch key condscvi save
**PR:** #2629 | **Last activity:** 2024-06-21T16:09:38Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2629

adds a basic `CondSCVI` save file for backwards compatibility testing in #2626. generated as follows:
```
adata = synthetic_iid()
CondSCVI.setup_anndata(adata, "labels")
model = CondSCVI(adata)
model.train(max_epochs=1)
model.save(".../tests/test_data/condscvi_pre_batch")
```

## #2626: feat(model): support batch key in condscvi
**PR:** #2626 | **Last activity:** 2024-06-21T16:09:38Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 4 | **Created:** 2024-03-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2626

closes #2623

**@martinkim0:** @canergen The main backwards compatibility concern right now is that, with the current `AnnDataManager` setup with a batch key, the model will receive a tensor of zeroes for `batch_index` even if `batch_key` is `None`.

There's not a straightforward way to distinguish this case from the case where a `batch_key` is registered but all observations have the same batch assignment. However, we'd like to treat the latter differently from the former because of backwards compatibility.

This is because a `batch_index` of zeros will still be passed into the encoder (if `encode_covariates` is `True`) and the decoder, and will affect model training. So anyone repeating model training from a previous version will see different results.

There are two potential ways to address this:
1. Modify …

**@martinkim0:** @canergen Here's an initial exploration with using the batch key. TLDR Seems fine but can lead to overintegration when training for too long.
[condscvi_batch.pdf](https://github.com/scverse/scvi-tools/files/14763827/condscvi_batch.pdf)

**@martinkim0:** Losses are very similar across the runs:
<img width="1079" alt="Screenshot 2024-03-26 at 12 35 32" src="https://github.com/scverse/scvi-tools/assets/46072231/01ca3abb-3d35-4078-9a41-f995a9a4e5a6">

**@canergen:** We have quite some different datasets to see better integration. You need to run one UMAP per coarse celltype above. I don't think those are necessary but I requested only support to get the key into DestVI :).

## #2611: feat(external): add velovi to external
**PR:** #2611 | **Last activity:** 2024-06-21T16:09:37Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 6 | **Created:** 2024-03-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2611

closes feature request #2610

**@adamgayoso:** cc @WeilerP

**@WeilerP:** @martinkim0, the idea was to have velovi as part of the `scvelo` package. Either way is fine for me, we should just only have one option, IMO. What do you think, @adamgayoso?

**@adamgayoso:** So I'm mostly indifferent, I had forgotten about this. But a few thoughts:

1. I think it will be easier to maintain if it's in scvi-tools because then it's easier to integrate any API changes (so that @martinkim0 doesn't have to make PRs into scvelo).
2. In that scenario, scvelo would export the model here, special utilities could be removed from here and kept only in scvelo, and the docs here can point to the scvelo docs for complete usage.

But really I think either is fine. @martinkim0 perhaps you should revert this as we make a decision.

**@WeilerP:** I think that's totally reasonable and the better option! Let's keep it here and I'll remove it from scvelo.

**@martinkim0:** Great! So I'm going to keep this commit then but remove the utility functions (`get_permutation_scores` and `preprocess_data`) and open a PR to add them to scvelo. Does that sound good?

**@WeilerP:** > Great! So I'm going to keep this commit then but remove the utility functions (`get_permutation_scores` and `preprocess_data`) and open a PR to add them to scvelo. Does that sound good?

Sounds good to me! Let's discuss everything else in the corresponding PR. Thanks in advance!

## #2599: chore(train): deprecate metrics callback and additional_val_metrics
**PR:** #2599 | **Last activity:** 2024-06-21T16:09:37Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-03-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2599

**@martinkim0:** closed in favor of #2646

## #2588: remove `InvalidParameterError`
**PR:** #2588 | **Last activity:** 2024-06-21T16:09:36Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2588

## #2576: [feat] implementation of batch embeddings for `SCVI`
**PR:** #2576 | **Last activity:** 2024-06-21T16:09:36Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-28 | **URL:** https://github.com/scverse/scvi-tools/pull/2576

## #2574: [feat] add extendable embedding class
**PR:** #2574 | **Last activity:** 2024-06-21T16:09:36Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-28 | **URL:** https://github.com/scverse/scvi-tools/pull/2574

## #2561: refactor `scvi.autotune` with functional API
**PR:** #2561 | **Last activity:** 2024-06-21T16:09:35Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2561

- Remove `Tunable` and `TunableMixin` in favor of no validation checks of search space
- Remove `ModelTuner` in favor of functional API with `run_autotune`
- Remove `TunerManager` in favor of `AutotuneExperiment` that implements similar checks with no validation of metrics or parameters

## #2467: Add API for custom dataloaders in `SCVI`
**PR:** #2467 | **Last activity:** 2024-06-21T16:09:33Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2467

This commit enables users to bypass the default workflow of setting up an `AnnData` and initializing a model with it in order to train, and instead being able to train a model directly with a custom dataloader.

- Make `adata` argument optional in `SCVI`, which sets a `_module_init_on_train` flag (through `BaseModelClass`) if no `adata` is passed in
- This causes the module init to be delayed until train time since we won't have access to certain arguments (*e.g.* `n_input` and `n_batch`) that must be inferred from the data
- Add an optional `data_module` argument to `UnsupervisedTrainingMixin.train` that must be a `LightningDataModule` and must be passed in if the model was not initialized with `adata`

Set as an experimental feature for now. Will expand to models other than `SCVI` when the implementation and API stabilize.

## #2291: Add FAQ page
**PR:** #2291 | **Last activity:** 2024-06-21T16:09:31Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2023-10-12 | **URL:** https://github.com/scverse/scvi-tools/pull/2291

-   [ ] Closes #2288
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed.
-   [ ] Added type annotations to new arguments/methods/functions.
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature.
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label.

## #2593: initial changes for scib metrics callback
**PR:** #2593 | **Last activity:** 2024-05-29T17:56:33Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2593

## #2775: Add normal distribution modelling of scVI for handling log-normalized data
**PR:** #2775 | **Last activity:** 2024-05-19T01:58:49Z
**State:** closed | **Author:** @HelloWorldLTY | **Comments:** 4 | **Created:** 2024-05-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2775

Hi, I have implemented a normal-distribution-based scVI to handle data after log-normalization. Would you please review it? I have tested the clustering performance of it and it looks good. Thanks.

**@martinkim0 (review, changes requested):** Hi, thanks for your contribution. Looks good so far - could you add the following please:

- A release note in `CHANGELOG.md`
- Tests
- Possibly a small benchmark notebook showing how it performs vs. other distributions

**@HelloWorldLTY:** Hi, I have modified the changelog.

For the tests, I am a bit confused. It seems that I had I/O error, how to address it?

For the testing, shall I directly use the datasets from the tutorial? Do you have any recommendation? Thanks a lot.

**@martinkim0:** Hi @HelloWorldLTY, thanks so much for this initial PR! I've merged #2780 that adds support for this (I updated the docstrings and changelog).

**@HelloWorldLTY:** Thanks a lot.

## #2802: Mmd noamgal
**PR:** #2802 | **Last activity:** 2024-05-15T21:41:38Z
**State:** closed | **Author:** @noamgal | **Comments:** 1 | **Created:** 2024-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2802

**@noamgal:** The colab notebook related to this project is:
[VAE-MMD-noamg.ipynb](https://colab.research.google.com/drive/1lI-1tzMbLCYwJCEhHRrxnuIgIjRt5LFr?usp=sharing)

## #2780: feat(model): add normal distribution support for scvi
**PR:** #2780 | **Last activity:** 2024-05-15T19:32:59Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2780

users will see a warning pop up when setting up the dataset since it won't be count data.

## #2798: ci: add pytest-pretty plugin, register custom marks
**PR:** #2798 | **Last activity:** 2024-05-15T18:21:46Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2798

as suggested on the pytest-pretty documentation, adds an env variable COLUMNS set to 120 that displays wider outputs for pytest, making it easier to visualize error messages.

also explicitly registers our custom pytest marks on the pyproject so that there are no warnings on collection.

## #2796: ci: mark mrvi tests as optional
**PR:** #2796 | **Last activity:** 2024-05-15T18:02:53Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2796

## #2787: feat(module): change base module to support jax device removal
**PR:** #2787 | **Last activity:** 2024-05-15T17:26:35Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2787

jax 0.4.27 removed the device method of arrays in favor of devices, in order to add support for distributed cpu. this method has been deprecated since jax 0.4.21.

the strategy here may need to be adjusted for multi device settings as we currently just return the first device.

## #2756: feat(external): add mrvi
**PR:** #2756 | **Last activity:** 2024-05-10T18:35:06Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 16 | **Created:** 2024-04-29 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2756

**@martinkim0:** I'm going to use this branch as a staging branch and merge additional PRs into this one. To do:

- [x] Either make tests run faster or mark them as optional as they take ~20 min right now
- [x] Refine all docstrings
- [x] Add to API reference
- [x] Add tutorial to docs
- [x] Finalize user guide

**@justjhong on `src/scvi/external/mrvi/_constants.py`:** let's move this into REGISTRY_KEYS

**@justjhong (review, commented):** The requirement "statsmodels>=0.13.0" needs to be added (used for multiple test correction, lightweight package so shouldn't be a problem).

**@martinkim0:** > The requirement "statsmodels>=0.13.0" needs to be added

@justjhong Is there a particular reason for the lower bound?

**@justjhong:** @martinkim0 not aware of any specific reason

**@justjhong:** As mentioned offline, let's change statsmodels to scipy false_discovery_control since we already indirectly depend on scipy. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.false_discovery_control.html

**@justjhong on `src/scvi/external/mrvi/_model.py`:** .iloc[indices] to prevent FutureWarning spam

**@martinkim0 on `src/scvi/external/mrvi/_module.py`:** This argument is currently not being used in the forward pass - is the plan to add support for this or should we remove it?

**@justjhong on `src/scvi/external/mrvi/_module.py`:** yes let's remove, i can do this

**@justjhong on `CHANGELOG.md`:** ```suggestion
- Add {class}`scvi.external.MRVI` for modeling sample-level heterogeneity in single-cell RNA-seq data {pr}`2756`.
```

**@justjhong on `src/scvi/utils/_docstrings.py`:** ```suggestion
    integer categories and saved to `adata.obs['_scvi_sample']`. If `None`, assigns the same sample
```

**@justjhong (review, approved):** Looks great!! Thanks for all the work 👍  As discussed, let's hold off until we have an idea of the timeline

**@martinkim0:** tests failing due to new torchmetrics release

**@justjhong on `src/scvi/external/mrvi/_module.py`:** ```suggestion
        Number of latent variables for ``z``.
```

**@justjhong on `src/scvi/external/mrvi/_module.py`:** I'd like to raise a warning if n_latent is set lower than n_latent_u. what's the best way to do this @martinkim0 ?

**@martinkim0 on `src/scvi/external/mrvi/_module.py`:** I can take a look at this!

## #2790: Update MrVI reference
**PR:** #2790 | **Last activity:** 2024-05-10T17:47:56Z
**State:** merged | **Author:** @justjhong | **Comments:** 1 | **Created:** 2024-05-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2790

**@martinkim0 (review, approved):** lgtm thx

## #2789: SCVI-MMD HW task
**PR:** #2789 | **Last activity:** 2024-05-10T08:05:43Z
**State:** closed | **Author:** @o869k | **Comments:** 0 | **Created:** 2024-05-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2789

Link to google colab:
https://colab.research.google.com/drive/1PmbWH4rVblqfZ9TCkzmGD1MBvBSvirdu?usp=sharing

## #2783: build: upperbound on torchmetrics
**PR:** #2783 | **Last activity:** 2024-05-09T17:50:38Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2783

newest torchmetrics release causes an io error on tests collection as seen here: https://github.com/scverse/scvi-tools/actions/runs/8974265349/job/24646281639. has something to do with it's next pretty-errors dependency and how it interacts with pytest.

temporary upperbound while I figure out what's going on.

## #2776: docs: update tutorials head
**PR:** #2776 | **Last activity:** 2024-05-06T17:33:27Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-06 | **URL:** https://github.com/scverse/scvi-tools/pull/2776

## #2761: docs: add mrvi user guide
**PR:** #2761 | **Last activity:** 2024-05-02T20:41:00Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 14 | **Created:** 2024-04-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2761

**@canergen on `docs/user_guide/models/mrvi.md`:** What's cellular and molecular? Can we just say molecular?

**@canergen on `docs/user_guide/models/mrvi.md`:** Is this unique over other models?

**@canergen on `docs/user_guide/models/mrvi.md`:** Target covariate?

**@canergen on `docs/user_guide/models/mrvi.md`:** Add here optional celltype labels?

**@justjhong on `docs/user_guide/models/mrvi.md`:** no (mostly because the only fair benchmarks are the composition ones), but i'd still like to leave it since by omission it implies we arent scalable (same note is in the other user guides).

**@PierreBoyeau on `docs/user_guide/models/mrvi.md`:** ```suggestion
MrVI conducts both **exploratory analyses** (locally dividing samples into groups based on molecular properties)
and **comparative analyses** (comparing pre-defined groups of samples in terms of differential expression and differential abundance) at single-cell resolution.
It can capture nonlinear and cell-type specific variation of sample-level covariates on gene expression.
```

**@PierreBoyeau on `docs/user_guide/models/mrvi.md`:** ```suggestion
Additionally, it requires specification, for each cell $n$ of
```

**@PierreBoyeau on `docs/user_guide/models/mrvi.md`:** ```suggestion
- a sample-level target covariate $s_n$, that typically corresponds to the sample ID,
which defines which sample entities will be compared in explorary and comparative analyses.
- nuisance covariates $b_n$ (e.g. sequencing run, processing day).

Optionally, MrVI can also take as input
- Cell-type labels for improved integration across samples, via a guided mixture of Gaussians prior.
- Additional sample-level covariates of interest $c_s$ for each sample $s$ (e.g.
  disease status, age, treatment) for comparative analysis.
```

**@PierreBoyeau on `docs/user_guide/models/mrvi.md`:** ```suggestion
Here, $u_n$ captures broad cell states invariant to sample and batch,
while $z_n$ augments $u_n$ with sample-specific effects while correcting for nuisance covariate effects
```

**@PierreBoyeau on `docs/user_guide/models/mrvi.md`:** ```suggestion
Gene expression is obtained from $z_n$ using multi-head attention mechanisms to
flexibly model batch and sample effects.
```

**@PierreBoyeau on `docs/user_guide/models/mrvi.md`:** ```suggestion
1. For each cell state $u_n$ (cell $n$), compute counterfactual cell states $z^{(s)}_n$ for all possible samples $s$
2. Compute cell-specific sample-sample distance matrices $D^{(n)}$ based on the Euclidean distance between all pairs of $z^{(s)}_n$
3. Cluster cells based on their $D^{(n)}$ to find cell populations with distinct sample stratifications
```

**@PierreBoyeau (review, changes requested):** LGTM. I made some suggestions, mostly to avoid repetitions, remove lists that can be replaced by text, and give more details

**@PierreBoyeau on `docs/user_guide/models/mrvi.md`:** ```suggestion
### Comparative analysis

MrVI also enables supervised comparative analysis to detect cell-type specific DE and DA between sample groups.


#### Differential expression
At a high level, the DE procedure regresses, within each cell $n$, counterfactual cell states $z^{(s)}_n$ on sample-level covariates $c_s$ of interest for analysis as
$z^{(s)}_n = \beta_n c_s + \beta_0 + \epsilon_n$.
For instance, if $c_s$ is a binary covariate, then $\beta_n$ will capture the shift (in $z$-space) induced by samples for which $c_s = 1$ compared to samples for which $c_s = 0$.

This procedure, repeated for all cells, allows several downstream analyses.
First, comparing the norm of $\beta_n$ (using $\chi^2$ statistics) across cells can identify cell-states that vary the most for a gi …

**@PierreBoyeau on `docs/user_guide/models/mrvi.md`:** Sorry I have issues with suggestions, but I would remove all of this

```
The advantages of MrVI are:

 - Facilitates both exploratory analysis to divide samples into groups based on
     molecular properties and comparative analysis to compare pre-defined groups of samples.
 - Provides single-cell-resolution differential expression and differential abundance estimates.
 - Captures nonlinear, cell-type specific effects of sample-level covariates on gene expression.
 - Scales to large datasets with millions of cells and hundreds of samples.

 The limitations of MrVI include:

 - Requires specification of sample-level target (i.e., of biological interest) and nuisance (i.e., introduces undesired variation) covariates.
 - Differential expression procedure does not provide single …

## #2773: add mrvi tutorial to index
**PR:** #2773 | **Last activity:** 2024-05-02T00:57:16Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2773

## #2772: Remove unused continuous covs from MrVI
**PR:** #2772 | **Last activity:** 2024-05-01T23:36:02Z
**State:** merged | **Author:** @justjhong | **Comments:** 0 | **Created:** 2024-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2772

## #2618: feat(ci): set up cirun for gpu tests
**PR:** #2618 | **Last activity:** 2024-05-01T23:17:12Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-19 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2618

adds a cirun configuration for GPU tests. given that certain instances may not be available during testing time as well as initialization taking a while, I think it only makes sense to use cirun/aws for multi-gpu tests and keep single-gpu ones on self-hosted.

## #2771: Speed up MrVI tests
**PR:** #2771 | **Last activity:** 2024-05-01T23:15:05Z
**State:** merged | **Author:** @justjhong | **Comments:** 0 | **Created:** 2024-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2771

Reduces test time ~30% by caching trained model where possible

## #2738: feat(model): support saving models initialized without anndata
**PR:** #2738 | **Last activity:** 2024-05-01T20:47:21Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2738

## #2696: Save per-modality feature names for MuData models
**PR:** #2696 | **Last activity:** 2024-05-01T20:45:48Z
**State:** closed | **Author:** @ethanweinberger | **Comments:** 5 | **Created:** 2024-04-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2696

Current MuData-based models save their `var_names` as a single list, with no information on which feature came from which modality. This is problematic for certain downstream features (e.g. reference mapping [#2393](https://github.com/scverse/scvi-tools/issues/2393)) which require knowledge of features' modalities. This PR thus modifies the base `save` function to save `var_names` as a dictionary for MuData models, where each key is a modality and each value is that modality's features. In anticipation of potential backwards compatibility issues, this PR also includes a `convert_legacy_mudata_save` method to update earlier MuData models saved under the previous scheme.

@martinkim0 @canergen Per our discussion I added convenience functions for converting legacy models saved with the old MuData var names saving scheme (as opposed to just waiting until scvi-tools 2.0 and not worrying about backwards compatibility). I made this a separate PR from the scArches MuData PR (https://github.com/scverse/scvi-tools/pull/2578) to keep each PR more focused/reduce reviewer burden.

**@ethanweinberger on `scvi/model/base/_base_model.py`:** Leaving 1.XX as a placeholder pending discussion on when this change should be incorporated

**@martinkim0 (review, commented):** Hi @ethanweinberger, thanks so much for taking a stab at this. I think the changes to mudata saves makes a lot of sense. However, I'd like to approach converting legacy saves a bit differently since we already have a legacy save convert method, so this might be confusing to users.

What I'd like to propose is the following:
- new mudata-based models save per-mod var names by default (and raise a user warning here)
- detect old model saves in `load` and implicitly convert them to the new format (and raise an implicit modification warning)
- this means that new model saves won't be compatible with previous versions (but in this case we'll recommend upgrading scvi-tools)

Let me know what you think!

**@martinkim0:** Just to add to my comment above, we do some validation checking that the saved var names match with the loaded mudata in `load`.

In the case where an old model save is loaded with new code, we can just check that the union of per-mod var names in the mudata is equal to the var names in the model save (since I believe the top level var names in mudata corresponds to the union of all mods).

**@ethanweinberger:** Hi @martinkim0

Your suggested path forward largely makes sense to me. My one question is: what's the logic behind raising a user warning with the new default save scheme (i.e., saving per-mod var names for new mudata models)?

**@martinkim0:** sorry for the delay - I've merged support for this with #2769. thanks for putting in this initial pr! i'll close this now.

## #2769: feat(model): save mudata var names per modality
**PR:** #2769 | **Last activity:** 2024-05-01T20:43:24Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2769

previously, mudata-based models (totalvi and tangram) saved variable names in a flat array with values concatenated across all modalities - this is what happens when MuData.var_names is called directly. this is an issue for performing scarches on such a model as we cannot pad with zeros without being able to map individual variable names back to their respective modalities.

this commit sets the default to saving per-modality var names as a dictionary, with keys corresponding to modality keys and values to variable names. additionally, it adds a flag to the save method in case a user wants to use the legacy saving format.

old model saves will still be loaded successfully as the code will detect if the legacy save was used and validate var_names accordingly.

BREAKING CHANGE: changes the default saving scheme for mudata-based models. see above for details.

**@martinkim0:** edge case: if a user decides to change a modality between saving and loading a model (_including_ modalities not used directly), this will raise an error on our end. this issue is also present in the old code.

the solution would be to only save var names for modalities registered with the model - will be tackled in a separate pr.

## #2742: feat(model): save mudata var_names per modality
**PR:** #2742 | **Last activity:** 2024-05-01T20:39:31Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2742

## #2768: update module class names
**PR:** #2768 | **Last activity:** 2024-05-01T19:44:37Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2768

## #2767: add mrvi to api docs
**PR:** #2767 | **Last activity:** 2024-05-01T19:28:49Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2767

## #2762: replace statsmodels with scipy stats
**PR:** #2762 | **Last activity:** 2024-05-01T18:16:02Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 4 | **Created:** 2024-04-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2762

**@justjhong on `src/scvi/external/mrvi/_model.py`:** should be false_discovery_control, not rate. let's make sure this one passes tests.

**@martinkim0:** Tests are currently failing because `pvalue` has NaNs (before `false_discovery_control` is called). This wasn't being caught before for some reason (does statsmodels not check for NaNs?)

**@justjhong:** @martinkim0 good catch, looks like statsmodels would just output nans. This happens when the input to chi2.cdf is 0 (which usually shouldn't happen -  happens here since its barely training I assume), but we can still correctly handle this case by making the pval 1 for these examples.

**@martinkim0:** Awesome, thanks for pushing the changes

## #2765: docs: update contributing guide
**PR:** #2765 | **Last activity:** 2024-05-01T18:11:35Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2765

## #2764: Address future warning in distances function
**PR:** #2764 | **Last activity:** 2024-05-01T03:37:07Z
**State:** merged | **Author:** @justjhong | **Comments:** 0 | **Created:** 2024-05-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2764

## #2763: rename mrvi class for consistent styling
**PR:** #2763 | **Last activity:** 2024-05-01T01:53:02Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2763

## #2757: docs(external): add typing and docstrings for mrvi, remove laplace scaling
**PR:** #2757 | **Last activity:** 2024-04-30T22:51:26Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 6 | **Created:** 2024-04-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2757

**@martinkim0 on `src/scvi/external/mrvi/_module.py`:** Would love to get input on these

**@martinkim0 on `src/scvi/external/mrvi/_module.py`:** This one too

**@justjhong on `src/scvi/external/mrvi/_module.py`:** Whether to use the MAP estimate to approximate the posterior of ``z`` given ``u``

**@justjhong on `src/scvi/external/mrvi/_module.py`:** z_u_prior
    Whether to place a Gaussian prior on ``z`` given ``u``.
z_u_prior_scale
    Natural log of the scale parameter of the Gaussian prior placed on ``z`` given ``u``. Only applies of ``learn_z_u_prior_scale=False``.
u_prior_scale
    Natural log of the scale parameter of the Gaussian prior placed on ``u``. If ``u_prior_mixture=True``, this scale applies to each mixture component distribution.
u_prior_mixture
    Whether to use a mixture of Gaussians prior for ``u``.
u_prior_mixture_k
    Number of mixture components to use for the mixture of Gaussians prior on ``u``.
learn_z_u_prior_scale
    Whether to learn the scale parameter of the prior distribution of ``z`` given ``u``.
scale_observations
    Whether to scale the loss associated with each observation by the tota …

**@justjhong (review, commented):** Thank you so much for this!

**@martinkim0:** Thanks @justjhong! Just removed instances of laplace and As in the code.

## #2758: ci: run tests on pr to any branch
**PR:** #2758 | **Last activity:** 2024-04-29T17:19:23Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2758

## #2751: build: remove explicit upperbounds for ray and lightning
**PR:** #2751 | **Last activity:** 2024-04-23T22:13:56Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-23 | **URL:** https://github.com/scverse/scvi-tools/pull/2751

## #2748: feat(model): support custom dataloaders in vaemixin
**PR:** #2748 | **Last activity:** 2024-04-23T22:13:42Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-04-23 | **URL:** https://github.com/scverse/scvi-tools/pull/2748

adds custom dataloader arguments to vaemixin methods. currently does not check that the dataloader outputs in the correct format such that errors will be raised at the module level, which will potentially be confusing.

also includes a refactor of some of the vaemixin methods, including more detailed and consistent docstrings.

**@martinkim0:** for consistency, the `data_module` argument in `train` should be renamed to `datamodule`, in line with `dataloader`.

## #2749: refactor: rename data_module to datamodule
**PR:** #2749 | **Last activity:** 2024-04-23T21:49:47Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-23 | **URL:** https://github.com/scverse/scvi-tools/pull/2749

BREAKING CHANGE: renames data_module argument to datamodule in train methods.

## #2745: docs: remove contrastive dataloader and splitter from api ref
**PR:** #2745 | **Last activity:** 2024-04-22T23:16:54Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2745

## #2744: misc: add node_modules to gitignore
**PR:** #2744 | **Last activity:** 2024-04-22T23:14:57Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2744

## #2739: feat(data): add explicit synthetic protein and region var names
**PR:** #2739 | **Last activity:** 2024-04-22T22:21:53Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2739

## #2187: Remove chex upperbound
**PR:** #2187 | **Last activity:** 2024-04-19T15:19:40Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 5 | **Created:** 2023-07-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2187

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed.
-   [ ] Added type annotations to new arguments/methods/functions.
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature.
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label.

**@martinkim0:** Fails because the latest numba (0.57.1) and chex (0.1.81) have incompatible numpy dependencies (<=1.24 and >=1.25 respectively).

See the numba tracker for 1.25 support, which should fix this: https://github.com/numba/numba/issues/8698. Numba 0.58 expected to release on the week of 2023-08-07

**@martinkim0 on `pyproject.toml`:** ```suggestion
```

**@jykr:** chex<=0.1.8 is not compatible with the newest version of Jax (0.4.26) due to the use of KeyArray (see https://github.com/google-deepmind/chex/issues/332, https://github.com/google-deepmind/chex/compare/v0.1.8...master), leading to installation error. Updating to chex 0.1.86 resolved the issue.

**@canergen:** In the newest release there is no dependency on chex anymore in scVI-tools but we instead removed the uses of it. Are you facing issues with the newest release? Can you check your version?

**@jykr:** Ah I was working on the previous version (1.1.0), thanks!

## #2734: Backport PR #2733 on branch 1.2.x (refactor(model): substitute save file names with constants)
**PR:** #2734 | **Last activity:** 2024-04-17T20:28:05Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2734

`scvi.model.base._constants.SAVE_KEYS` now contains common constants for save and load functions.

(cherry picked from commit edd1fa1511d185ad20586d665cd142b2b5020f60)

## #2731: refactor(model): move base model utils to new files
**PR:** #2731 | **Last activity:** 2024-04-17T20:00:53Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2731

- moves `scvi.model.base._utils._load_legacy_saved_files` to `scvi.model.base._save_load._load_legacy_saved_files`
- moves `scvi.model.base._utils._load_saved_files` to `scvi.model.base._save_load._load_saved_files`
- moves `scvi.model.base._utils._initialize_model` to `scvi.model.base._save_load._initialize_model`
- moves `scvi.model.base._utils._validate_var_names` to `scvi.model.base._save_load._validate_var_names`
- moves `scvi.model.base._utils._prepare_obs` to `scvi.model.base._de_core._prepare_obs`
- moves `scvi.model.base._utils._de_core` to `scvi.model.base._de_core._de_core`
- moves `scvi.model.base._utils._fdr_de_prediction` to `scvi.model.base._de_core_._fdr_de_prediction`
- refactors imports accordingly

## #2730: feat: support per mod var names saves for mudata
**PR:** #2730 | **Last activity:** 2024-04-17T18:07:15Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2730

## #2717: docs: rearrange api reference
**PR:** #2717 | **Last activity:** 2024-04-16T19:22:41Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2717

## #2727: build: remove criticism from optional deps
**PR:** #2727 | **Last activity:** 2024-04-15T16:57:05Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-15 | **URL:** https://github.com/scverse/scvi-tools/pull/2727

amends #2669 to remove criticism from optional dependencies

## #2724: docs: remove velovi preprocess from api
**PR:** #2724 | **Last activity:** 2024-04-11T20:05:01Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2724

amends #2637 by also removing the velovi preprocess functions from the api reference

## #2721: fix(train): address typo in save checkpoint callback
**PR:** #2721 | **Last activity:** 2024-04-11T19:57:56Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2721

closes #2720

## #2636: docs: update installation instructions
**PR:** #2636 | **Last activity:** 2024-04-11T18:48:26Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 3 | **Created:** 2024-03-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2636

**@LevyNat on `docs/installation.md`:** can we keep this?

**@martinkim0 on `docs/installation.md`:** I updated it to this:

> For `conda`, we recommend using the Miniforge distribution, which is generally faster than the
official distribution and comes with conda-forge as the default channel (where scvi-tools is
hosted).

**@martinkim0 on `docs/installation.md`:** The repo recommends using miniforge over mambaforge now

## #2712: docs: update contributing and developer guides
**PR:** #2712 | **Last activity:** 2024-04-10T23:34:55Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2712

updates the developer documentation:

- renames docs/contributing/index.md -> docs/developer/code.md
- adds docs/developer/index.md that points to maintenance and contributing guides
- adds docs/developer/maintenance.md that pulls some sections from the old docs/contributing/index.md (such as backporting) to a dedicated maintenanance docs page

## #2713: docs: update readme
**PR:** #2713 | **Last activity:** 2024-04-10T23:02:39Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2713

## #2710: chore: transition to src layout
**PR:** #2710 | **Last activity:** 2024-04-10T20:04:51Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2710

## #2702: chore(misc): add markdown lint and format
**PR:** #2702 | **Last activity:** 2024-04-09T15:37:39Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2702

- adds mdformat and markdownlint-cli as pre-commit hooks
- excludes markdown files under docs/, to be considered for addition later (formatting was messing up math sections in user guides)
- cleans up links in readme
- standardizes headers in changelog

## #2707: chore(misc): update github stars badge
**PR:** #2707 | **Last activity:** 2024-04-09T15:37:25Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2707

## #2704: chore(release): bump version to 1.1.3
**PR:** #2704 | **Last activity:** 2024-04-08T21:23:35Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2704

## #2700: chore(misc): add markdown lint and format
**PR:** #2700 | **Last activity:** 2024-04-08T19:34:52Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2700

## #2697: chore(external): add note and warning for solo predict breaking change
**PR:** #2697 | **Last activity:** 2024-04-08T17:32:38Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2697

amends #2689 to add a note in the changelog as well as a warning noting that it is a breaking change.

## #2689: fix(external): ensure solo soft predict returns probs
**PR:** #2689 | **Last activity:** 2024-04-08T17:17:38Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 4 | **Created:** 2024-04-04 | **URL:** https://github.com/scverse/scvi-tools/pull/2689

BREAKING CHANGE: SOLO.predict used to incorrectly return logits instead of probabilities when soft=True (the default option). this pr fixes that but it is a breaking change.

closes #2688

**@canergen:** It needs to be labeled as breaking change. It might be some folks use softmax after SOLO (I do). I guess it's better to also print a warning about the change for scVI-tools 1.3.

**@martinkim0:** > It needs to be labeled as breaking change. It might be some folks use softmax after SOLO (I do). I guess it's better to also print a warning about the change for scVI-tools 1.3.

Right - I forgot to do that. This is slated to be released with 1.1.3, should we revert it then? It's technically a bug fix so IMO it should be fine.

**@canergen:** I think it's fine to release with 1.1.3 and I prefer outputting probabilities. I agree the code was wrong and not the documentation. However, we should highlight this change as it might affect analysis scripts. I'm open whether it outputs a warning or not but the release note should contain a breaking change.

**@martinkim0:** Makes sense! I'll add a warning and a note to the changelog.

## #1805: Fix observed variable detection
**PR:** #1805 | **Last activity:** 2024-04-07T23:54:17Z
**State:** closed | **Author:** @vitkl | **Comments:** 3 | **Created:** 2022-11-24 | **URL:** https://github.com/scverse/scvi-tools/pull/1805

Create a separate method to detect observed sites and apply it everywhere necessary to automatically exclude observed sites.

Fixes #1801

**@adamgayoso (review, commented):** What's the status of this @vitkl ?

**@vitkl:** Still a work in progress, unfortunately, the solution I added doesn't seem to exclude observed variables. I will do a deeper dive some time this year.

**@vitkl:** I think this should be addressable by removing different procedures for different AutoGuide classes (https://github.com/scverse/scvi-tools/pull/2695).

## #2686: Backport PR #2684 on branch 1.1.x (chore(misc): update ruff pre-commit and address fixes)
**PR:** #2686 | **Last activity:** 2024-04-04T01:16:52Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-04 | **URL:** https://github.com/scverse/scvi-tools/pull/2686

## #2684: chore(misc): update ruff pre-commit and address fixes
**PR:** #2684 | **Last activity:** 2024-04-04T01:16:04Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-04 | **URL:** https://github.com/scverse/scvi-tools/pull/2684

## #2681: chore(misc): update license for 2024
**PR:** #2681 | **Last activity:** 2024-04-04T00:48:31Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-04 | **URL:** https://github.com/scverse/scvi-tools/pull/2681

## #2680: chore(misc): add SIM to ruff lint select
**PR:** #2680 | **Last activity:** 2024-04-03T21:43:15Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2680

## #2678: chore(misc): upper bound lightning to 2.11
**PR:** #2678 | **Last activity:** 2024-04-03T17:06:04Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2678

## #2676: chore(misc): upper bound lightning to 2.3
**PR:** #2676 | **Last activity:** 2024-04-03T16:46:41Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2676

## #2644: chore(module): remove unused code paths in scanvae loss
**PR:** #2644 | **Last activity:** 2024-04-03T16:06:20Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 7 | **Created:** 2024-04-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2644

BREAKING CHANGE: removes unused code paths in the loss method of SCANVAE due to the default being `feed_labels=False`. internal functions that call this method either have their own default set to `feed_labels=False` or have `feed_labels=True` but don't pass it into the loss method (e.g. compute_elbo).

also adds typing within the modified file.

closes #2134

**@martinkim0 on `scvi/module/_scanvae.py`:** `feed_labels` is always `False` => `y` is always `None` => `is_labelled` is always `False`

**@martinkim0 on `scvi/module/_scanvae.py`:** could probably clean up this function call since `y` is always `None` - it would help with debugging and addressing #2429

**@martinkim0:** per our discussion in slack @canergen

**@martinkim0:** sanity check with the [Atlas-level integration of lung data](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/harmonization.html) tutorial:

[harmonization.pdf](https://github.com/scverse/scvi-tools/files/14829624/harmonization.pdf)

**@canergen:** LGTM! Would an old model still load? I guess so as all of these feed_labels are created dynamically. Otherwise, we need to update the scvi-hub scANVI models.

**@canergen:** Not sure it's breaking in this case as it was never active.

**@martinkim0:** Yeah I think it should be backwards compatible - we have tests for old scanvi loads.

## #2672: feat(train): add load_best_on_end argument to save checkpoint
**PR:** #2672 | **Last activity:** 2024-04-03T01:41:16Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-03 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2672

with this feature, the save checkpoint callback is feature-complete w.r.t. the current savebeststate callback.

needed before addressing #2568

## #2673: chore(train): deprecate savebeststate callback and save_best arg
**PR:** #2673 | **Last activity:** 2024-04-03T01:40:40Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-03 | **URL:** https://github.com/scverse/scvi-tools/pull/2673

closes #2568

## #2567: deprecate `SaveBestState`
**PR:** #2567 | **Last activity:** 2024-04-03T00:53:09Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2567

Users should now use `scvi.train.SaveCheckpoint` or the `enable_checkpointing` Lightning arg instead.

**@martinkim0:** closing in favor of #2673

## #2669: chore(misc): update direct dependencies
**PR:** #2669 | **Last activity:** 2024-04-03T00:07:56Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2669

adds the following as direct dependencies:

- tensorboard>=2.0 for upcoming #2645
- sparse>=0.14.0 for upcoming #2549 (it's also currently optional for cricitism)
- xarray>=2023.2.0 for upcoming #2549 (it's also currently optional for cricitism)

removes the following direct dependency specifications:

- optax: required by flax
- numpy>=1.21.0: anndata requires numpy>=1.23
- pandas>=1.0: anndata requires pandas>=1.4, !=2.1.0rc0, !=2.1.2
- scipy: anndata requires scipy>1.8, <1.13.0rc1
- h5py>=2.9.0: anndata requires h5py>=3.1
- tqdm>=4.56.0: lightning requires tqdm>=4.57.0, <4.67.0
- jax>=0.4.4: required by flax
- jaxlib>=0.4.3: required by flax
- torch>=1.8.0: lightning requires torch>=1.13.0, <2.3.0
- anndata>=0.7.5: mudata requires anndata>=0.8

these dependencies are only removed because other direct dependencies (1) also have them as direct dependencies and (2) have tighter version bounds/restrictions than we currently have.

## #2666: chore(ci): rename prerelease worflow to resolutions
**PR:** #2666 | **Last activity:** 2024-04-02T23:23:02Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **Labels:** resolution tests | **URL:** https://github.com/scverse/scvi-tools/pull/2666

## #2663: chore(ci): add prerelease flag
**PR:** #2663 | **Last activity:** 2024-04-02T23:12:16Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **Labels:** prerelease tests | **URL:** https://github.com/scverse/scvi-tools/pull/2663

## #2600: [ci] use uv for installs in linux
**PR:** #2600 | **Last activity:** 2024-04-02T22:51:18Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 2 | **Created:** 2024-03-06 | **Labels:** all tests | **URL:** https://github.com/scverse/scvi-tools/pull/2600

**@martinkim0:** meeseeksdev backport to 1.2.x

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2660: chore(ci): remove on push hook from optional test workflows
**PR:** #2660 | **Last activity:** 2024-04-02T22:50:57Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2660

## #2659: Backport PR #2600 on branch 1.1.x ([ci] use uv for installs in linux)
**PR:** #2659 | **Last activity:** 2024-04-02T22:46:42Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2659

## #2658: Backport PR #2600 on branch 1.2.x ([ci] use uv for installs in linux)
**PR:** #2658 | **Last activity:** 2024-04-02T22:45:24Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2658

## #2654: chore(ci): clean up workflow files
**PR:** #2654 | **Last activity:** 2024-04-02T22:28:24Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **Labels:** all tests | **URL:** https://github.com/scverse/scvi-tools/pull/2654

## #2657: Backport PR #2654 on branch 1.2.x (chore(ci): clean up workflow files)
**PR:** #2657 | **Last activity:** 2024-04-02T22:26:53Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2657

## #2656: Backport PR #2654 on branch 1.1.x (chore(ci): clean up workflow files)
**PR:** #2656 | **Last activity:** 2024-04-02T22:25:29Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2656

## #2653: chore(misc): rename dotfiles, copy over .gitignore
**PR:** #2653 | **Last activity:** 2024-04-02T22:01:50Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2653

renames top-level config files as dotfiles, copies over .gitignore from the cookiecutter

## #2651: chore(misc): remove code of conduct
**PR:** #2651 | **Last activity:** 2024-04-02T21:24:56Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2651

## #2649: chore(docs): move release notes to changelog.md
**PR:** #2649 | **Last activity:** 2024-04-02T21:18:57Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2649

moves `docs/release_notes/index.md` to a top level `CHANGELOG.md`, which is in line with the scverse cookiecutter.

## #2648: feat(docs): add markdown format and lint
**PR:** #2648 | **Last activity:** 2024-04-02T20:48:31Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2648

## #2646: chore(train): remove metrics callback and additional_val_metrics
**PR:** #2646 | **Last activity:** 2024-04-02T19:56:42Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2646

## #2640: fix(model): fix docstring in multivi get_normalized_expression
**PR:** #2640 | **Last activity:** 2024-04-01T23:11:03Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-04-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2640

closes #2634

## #2637: chore(external): remove velovi preprocess functions
**PR:** #2637 | **Last activity:** 2024-03-29T20:16:58Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-29 | **URL:** https://github.com/scverse/scvi-tools/pull/2637

BREAKING CHANGE: removes `scvi.external.velovi.get_permutation_scores` and `scvi.external.velovi.preprocess_data` based on discussion in #2611

## #2608: Deprecation warning for scvi.nn._utils.one_hot, in favour of PyTorch version
**PR:** #2608 | **Last activity:** 2024-03-21T23:50:24Z
**State:** merged | **Author:** @erleholgersen | **Comments:** 11 | **Created:** 2024-03-11 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2608

Closes #2430 .

Somewhat cowardly approach as it still uses an internal helper function that respects the same API – let me know if you had something else in mind!

**@martinkim0 on `scvi/nn/_utils.py`:** ```suggestion
        "The `one_hot` function is deprecated in v1.2 and will be removed in v1.3. "
```

**@martinkim0 (review, commented):** Hi, thanks so much for putting in this PR!

Would it be possible to refactor so that we call the torch one_hot function directly instead of having a wrapper around it? Checking the index shape is nice, but I think we should be fine without it.

Also we can probably take out the explicit cast to float32 since I believe PyTorch should do it automatically in later operations.

**@erleholgersen:** Took a stab at refactoring to call torch `one_hot` directly.

I did run into errors from the `torch.einsum` and `torch.nn.functional.linear` functions on the data types, but I have solved that by doing the conversion for those function calls. I'm by no means a PyTorch data type expert, so let me know if there are better ways you had in mind!

**@martinkim0 on `scvi/external/cellassign/_module.py`:** ```suggestion
            to_cat.append(F.one_hot(tensors[REGISTRY_KEYS.BATCH_KEY].squeeze(-1), self.n_batch)
```
Could we actually call `.squeeze(-1)` on `tensors[REGISTRY_KEYS.BATCH_KEY]` instead of `squeeze(-2)` (for all instances of this)? I think it makes it a bit more clear.

**@martinkim0 (review, commented):** Thanks for addressing the previous comments! Just one minor comment on when squeeze is being called. Also sorry, didn't realize einsum and linear need explicit casts to float - seems reasonable to me to just call `float()` for these instances.

Also if possible could you add a release note under docs/release_notes/index.md for the v1.2 release? Thanks!

**@erleholgersen on `scvi/external/cellassign/_module.py`:** Oh this is a much better idea – thanks! Updated.

**@martinkim0 on `scvi/module/_multivae.py`:** ```suggestion
    n_layers_encoder
```

**@martinkim0 on `scvi/module/_multivae.py`:** ```suggestion
```

**@martinkim0 (review, approved):** Thanks once again! LGTM

**@erleholgersen:** Thanks @martinkim0! Not sure what's going on with the tests here. Do you usually handle merging the PRs, or is there anything more I should be doing?

**@martinkim0:** > Thanks @martinkim0! Not sure what's going on with the tests here. Do you usually handle merging the PRs, or is there anything more I should be doing?

I can take care of merging the PR. Some of our tests are broken (not because of this PR, though).

## #2615: feat(hub): add unsigned arg to hubmodel s3 pull
**PR:** #2615 | **Last activity:** 2024-03-19T17:21:45Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-17 | **Labels:** private tests | **URL:** https://github.com/scverse/scvi-tools/pull/2615

feature only added to `pull_from_s3` as users should authenticate if pushing to a bucket

## #2598: [DON'T MERGE] diff between 0.20.x and 1.0.x
**PR:** #2598 | **Last activity:** 2024-03-07T23:16:56Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2598

## #2605: [feat] add support for datamodules in autotune
**PR:** #2605 | **Last activity:** 2024-03-07T23:15:16Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2605

## #2603: [feat] add option to generate synthetic coords
**PR:** #2603 | **Last activity:** 2024-03-06T18:33:14Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-06 | **URL:** https://github.com/scverse/scvi-tools/pull/2603

## #2569: [ci] use uv for installs
**PR:** #2569 | **Last activity:** 2024-03-06T00:36:50Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2569

## #2596: [feat] use `accelerator` and `device` for `to_device`
**PR:** #2596 | **Last activity:** 2024-03-02T23:26:12Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2596

## #2587: [DON'T MERGE] diff between 0.20.x and 1.1.x
**PR:** #2587 | **Last activity:** 2024-03-02T00:57:50Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2587

## #2517: Add changes for tracking scib-metrics in autotune
**PR:** #2517 | **Last activity:** 2024-03-02T00:55:06Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-16 | **URL:** https://github.com/scverse/scvi-tools/pull/2517

Here's an example code snippet for how this works with SCVI:
```
import scvi
from scvi.autotune import ModelTuner
from scvi.train._scib_callback import ScibCallback

adata = scvi.data.synthetic_iid()
model_cls = scvi.model.SCVI
model_cls.setup_anndata(adata, batch_key="batch", labels_key="labels")

tuner = ModelTuner(model_cls)
tuner.fit(
    adata,
    use_defaults=True,
    metric="validation Batch correction",  # necessary
    train_kwargs={"callbacks": [ScibCallback(stage="validation")]},  # necessary
    validate_metrics=False,  # necessary
)
```
Code is not nice yet as the `TrainingPlan` has to accumulate and store the raw counts, latent representation, batches, and labels for this to work.

## #2594: [misc] use module constants, clean up typing and docs in `VAE`
**PR:** #2594 | **Last activity:** 2024-03-02T00:51:01Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2594

- move `METRIC_KEYS` in `scvi._constants` to `scvi.train._constants` since it's only used there
- add `MODULE_KEYS` to `scvi.module._constants`, use them in `VAE`

## #2590: [misc] address long comment lines
**PR:** #2590 | **Last activity:** 2024-03-01T20:50:51Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2590

## #2592: Backport PR #2590 on branch 1.1.x ([misc] address long comment lines)
**PR:** #2592 | **Last activity:** 2024-03-01T20:50:46Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2592

## #1477: Lightning 1.6 official
**PR:** #1477 | **Last activity:** 2024-03-01T17:46:14Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 1 | **Created:** 2022-03-30 | **URL:** https://github.com/scverse/scvi-tools/pull/1477

**@adamgayoso:** @jjhong922 I think we should get this in staged for 0.16.0. There will be more weird messages from this lightning release we will have to handle as we work on other 0.16.0 changes

## #1532: Fix `loss_kwargs` in `AdversarialTrainingPlan`
**PR:** #1532 | **Last activity:** 2024-03-01T17:46:10Z
**State:** merged | **Author:** @justjhong | **Comments:** 2 | **Created:** 2022-05-09 | **URL:** https://github.com/scverse/scvi-tools/pull/1532

**@adamgayoso:** meeseeksdev backport to 0.16.x

**@adamgayoso:** meeseeksdev backport to 0.16.x

## #1555: update versions of pytorch lightning, jinja, sphinx
**PR:** #1555 | **Last activity:** 2024-03-01T17:46:06Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 1 | **Created:** 2022-06-03 | **URL:** https://github.com/scverse/scvi-tools/pull/1555

Fixes https://github.com/scverse/scvi-tools/issues/1551

**@justjhong:** meeseeksdev backport to 0.16.x

## #1909: Patch jax device issues
**PR:** #1909 | **Last activity:** 2024-03-01T17:46:02Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 2 | **Created:** 2023-02-18 | **URL:** https://github.com/scverse/scvi-tools/pull/1909

**@adamgayoso:** meeseeksdev backport to 0.20.x

**@adamgayoso:** meeseeksdev backport to 0.20.x

## #1951: Fix fdr gene tagging when integers in var names/obsm columns
**PR:** #1951 | **Last activity:** 2024-03-01T17:45:57Z
**State:** merged | **Author:** @adamgayoso | **Comments:** 5 | **Created:** 2023-03-10 | **URL:** https://github.com/scverse/scvi-tools/pull/1951

For more context see the discussion on discourse:

https://discourse.scverse.org/t/questions-about-running-differential-expression/1137/8


When using totalVI, if protein counts are in obsm as np array and no column names are provided, we generate sequential integers. This causes indexing issues in the fdr tagging as the index is mixed between gene names and the integers.

**@adamgayoso on `tests/models/test_models.py`:** these were removed because they weren't doing anything

**@martinkim0 (review, approved):** LGTM

**@adamgayoso:** I just want @PierreBoyeau to give it a quick look

**@PierreBoyeau (review, approved):** Looks good to me!

**@adamgayoso on `scvi/model/base/_utils.py`:** ```suggestion
    is_pred_de = is_pred_de.loc[original_index]
```

## #2584: [releases] add date for 1.1.2
**PR:** #2584 | **Last activity:** 2024-03-01T17:45:12Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2584

## #2586: Backport PR #2584 on branch 1.1.x ([releases] add date for 1.1.2)
**PR:** #2586 | **Last activity:** 2024-03-01T17:45:00Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-03-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2586

## #2577: Feature/scarches mudata support
**PR:** #2577 | **Last activity:** 2024-02-29T00:10:23Z
**State:** closed | **Author:** @ethanweinberger | **Comments:** 0 | **Created:** 2024-02-28 | **URL:** https://github.com/scverse/scvi-tools/pull/2577

## #2570: [ci] switch from pytest-cov to coverage
**PR:** #2570 | **Last activity:** 2024-02-27T21:09:17Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2570

## #2521: Use uv for install in CI
**PR:** #2521 | **Last activity:** 2024-02-27T20:55:52Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2521

## #2564: [ci] add 1.2.x to build workflow
**PR:** #2564 | **Last activity:** 2024-02-27T19:28:01Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-27 | **URL:** https://github.com/scverse/scvi-tools/pull/2564

## #2559: [ci] add 1.2.x to test workflows
**PR:** #2559 | **Last activity:** 2024-02-26T18:28:49Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2559

## #2557: remove `reporter` argument in `ModelTuner`
**PR:** #2557 | **Last activity:** 2024-02-26T18:26:28Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2557

As of Ray 2.6, its backend will auto-detect the context it was called in (whether that be an interactive session or otherwise) and adjust the progress reporter accordingly. This was previously done our end, so the `reporter` argument is no longer needed. See https://github.com/ray-project/ray/issues/36949

## #2552: remove `use_defaults` arg from `ModelTuner`
**PR:** #2552 | **Last activity:** 2024-02-26T17:58:48Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2552

## #2553: [ci] remove pre flag from tests
**PR:** #2553 | **Last activity:** 2024-02-26T17:37:55Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-26 | **URL:** https://github.com/scverse/scvi-tools/pull/2553

## #2548: Possible prerelease tests fix
**PR:** #2548 | **Last activity:** 2024-02-23T17:56:36Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-02-23 | **Labels:** prerelease tests | **URL:** https://github.com/scverse/scvi-tools/pull/2548

**@martinkim0:** Prerelease tests are most likely failing due to the alpha release of [mpmath](https://pypi.org/project/mpmath/1.4.0a0/). Will reassess once a release candidate is out.

## #2542: [deprecation] deprecate `data.cellxgene`
**PR:** #2542 | **Last activity:** 2024-02-21T22:24:55Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2542

deprecation will land in 1.2 and will be removed in 1.3

## #1990: Adversarial Training Plan for Jax
**PR:** #1990 | **Last activity:** 2024-02-21T21:14:54Z
**State:** closed | **Author:** @justjhong | **Comments:** 1 | **Created:** 2023-03-30 | **URL:** https://github.com/scverse/scvi-tools/pull/1990

One minor issue is that this results in two forward passes of the model, one for the normal step and one for the training step

**@martinkim0:** Closing per discussion on Slack

## #2496: Test out jaxtyping in `VAE`
**PR:** #2496 | **Last activity:** 2024-02-21T20:59:18Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-02-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2496

**@martinkim0:** Closing as the syntax seems verbose for now. Need to figure out later a spec for making this consistent across the codebase.

## #2318: Split JAX into optional extra dependency
**PR:** #2318 | **Last activity:** 2024-02-21T20:56:45Z
**State:** closed | **Author:** @justjhong | **Comments:** 1 | **Created:** 2023-11-12 | **Labels:** dependencies | **URL:** https://github.com/scverse/scvi-tools/pull/2318

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed.
-   [ ] Added type annotations to new arguments/methods/functions.
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature.
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label.

**@martinkim0:** Closing this as #2482 has alleviated some of the issues related to JAX installations, but I think we should revisit pulling out JAX as an optional dependency in the future.

## #2538: [releases] start 1.1.2 release
**PR:** #2538 | **Last activity:** 2024-02-21T19:00:30Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2538

## #2534: add release date to 1.1.1 release
**PR:** #2534 | **Last activity:** 2024-02-21T18:55:50Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2534

Forgot to add release date for 1.1.1

## #2531: Address AnnData 0.10 deprecations
**PR:** #2531 | **Last activity:** 2024-02-21T18:53:25Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-21 | **URL:** https://github.com/scverse/scvi-tools/pull/2531

- Try importing `anndata.experimental.CSCDataset/CSRDataset` instead of `anndata._core.sparse_dataset.SparseDataset`
- Replace instances of `anndata.read` with `anndata.read_h5ad`

## #2486: Address various deprecation warnings
**PR:** #2486 | **Last activity:** 2024-02-21T18:36:12Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2486

## #2526: Update release checklist
**PR:** #2526 | **Last activity:** 2024-02-20T17:21:06Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-20 | **URL:** https://github.com/scverse/scvi-tools/pull/2526

## #2522: Allow for non-default user params in `POISSONVI`
**PR:** #2522 | **Last activity:** 2024-02-19T22:26:13Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2522

- match defaults for `dropout_rate` and `n_layers` with `PEAKVAE`
- pass in `n_hidden` and `n_latent` so that defaults don't always take precedence
- test that non-default user parameters apply correctly
- test that default parameters match `PEAKVI`

## #2518: Add CUDA 12 to CI
**PR:** #2518 | **Last activity:** 2024-02-16T21:22:26Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-16 | **URL:** https://github.com/scverse/scvi-tools/pull/2518

## #2514: Start 1.1.1 release
**PR:** #2514 | **Last activity:** 2024-02-14T00:43:17Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-14 | **URL:** https://github.com/scverse/scvi-tools/pull/2514

## #1530: batch specific dropout
**PR:** #1530 | **Last activity:** 2024-02-14T00:30:12Z
**State:** closed | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2022-05-05 | **URL:** https://github.com/scverse/scvi-tools/pull/1530

## #1770: MultiVI Speed up
**PR:** #1770 | **Last activity:** 2024-02-14T00:15:52Z
**State:** closed | **Author:** @marianogabitto | **Comments:** 2 | **Created:** 2022-10-26 | **URL:** https://github.com/scverse/scvi-tools/pull/1770

**@marianogabitto:** Do not Merge Yet... Testing Results Offline !

**@martinkim0:** Closing due to inactivity

## #1495: [WIP] Spatial deconv Stereoscope with numpyro
**PR:** #1495 | **Last activity:** 2024-02-14T00:15:29Z
**State:** closed | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2022-04-07 | **URL:** https://github.com/scverse/scvi-tools/pull/1495

This is actually pretty straightforward, though we definitely can add components to make this more reproducible and developer friendly

## #1146: [WIP] refactor Stereoscope to use pyro
**PR:** #1146 | **Last activity:** 2024-02-14T00:15:15Z
**State:** closed | **Author:** @adamgayoso | **Comments:** 0 | **Created:** 2021-09-03 | **URL:** https://github.com/scverse/scvi-tools/pull/1146

## #2319: Move chex to test dep
**PR:** #2319 | **Last activity:** 2024-02-14T00:13:26Z
**State:** closed | **Author:** @justjhong | **Comments:** 1 | **Created:** 2023-11-12 | **Labels:** dependencies | **URL:** https://github.com/scverse/scvi-tools/pull/2319

Move chex out to test dependencies. Aims to reduce issues between torch and jax implementations. Can close #2318 for now.

-   [ ] All code checks passed.
-   [x] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature.

**@martinkim0:** Closing as this has been addressed in #2482

## #2332: Change chex from default to test dependency
**PR:** #2332 | **Last activity:** 2024-02-14T00:12:33Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2023-11-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2332

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

**@martinkim0:** Optax requires chex so we will need to specify the chex upperbound.

## #2512: Bump to post2 and add date to release
**PR:** #2512 | **Last activity:** 2024-02-13T19:57:06Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-13 | **URL:** https://github.com/scverse/scvi-tools/pull/2512

## #2510: Bump to 1.1.0post1
**PR:** #2510 | **Last activity:** 2024-02-13T19:43:55Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-13 | **URL:** https://github.com/scverse/scvi-tools/pull/2510

## #2508: Update tutorials head for release
**PR:** #2508 | **Last activity:** 2024-02-13T18:49:54Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-13 | **URL:** https://github.com/scverse/scvi-tools/pull/2508

## #2506: Add back cellxgene-census as dep
**PR:** #2506 | **Last activity:** 2024-02-13T18:08:48Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-13 | **URL:** https://github.com/scverse/scvi-tools/pull/2506

## #2482: Remove chex dependency
**PR:** #2482 | **Last activity:** 2024-02-12T20:47:43Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2482

**@martinkim0:** meeseeksdev backport to 1.0.x

## #2472: Make xarray and sparse optional deps, remove chex dep, remove Pandas pin, support newest Ray, temp remove cellxgene dep
**PR:** #2472 | **Last activity:** 2024-02-12T20:45:58Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2472

- Change `xarray` and `sparse` to optional dependencies as they're only used for `RNAMixin.posterior_predictive_sample` and `PPC`
- Remove `chex` dependency (planning on adding this back as a test dependency once we have a better JAX testing framework) by changing `TuneAnalysis` to the standard dataclass and `LossOutput` as a `flax.struct.dataclass`
- Remove pin on Pandas as #2308 is resolved now
- Temporarily remove cellxgene-census dep
- Update autotune for new ray API

Need to find a cleaner way to modify `LossOutput` attributes post init.

**@martinkim0:** It's possible that cellxgene-census's upperbound of numpy < 1.25 is causing a lot of dependency issues as removing it leads to dependencies installing smoothly https://github.com/chanzuckerberg/cellxgene-census/issues/979

## #2504: Update ruff pre-commit
**PR:** #2504 | **Last activity:** 2024-02-12T18:14:36Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-12 | **URL:** https://github.com/scverse/scvi-tools/pull/2504

## #2502: Update tutorials head
**PR:** #2502 | **Last activity:** 2024-02-12T17:59:31Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2502

## #2497: Increase line length to 99
**PR:** #2497 | **Last activity:** 2024-02-11T05:35:06Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-02-10 | **URL:** https://github.com/scverse/scvi-tools/pull/2497

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2371: Add option to error on url response
**PR:** #2371 | **Last activity:** 2024-02-11T05:33:21Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2023-12-14 | **URL:** https://github.com/scverse/scvi-tools/pull/2371

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2498: Backport PR #2497 on branch 1.1.x (Increase line length to 99)
**PR:** #2498 | **Last activity:** 2024-02-11T05:30:51Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-11 | **URL:** https://github.com/scverse/scvi-tools/pull/2498

## #2494: Make `use_observed_lib_size` arg adjustable in `LDVAE`
**PR:** #2494 | **Last activity:** 2024-02-10T02:28:00Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2494

Closes #2493

## #2491: Remove default criticism import
**PR:** #2491 | **Last activity:** 2024-02-09T19:24:59Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-09 | **URL:** https://github.com/scverse/scvi-tools/pull/2491

## #2485: Use anndata `CSCDataset` and `CSRDataset` for type checks
**PR:** #2485 | **Last activity:** 2024-02-08T01:19:23Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2485

Addresses the following warning message:
```
<frozen abc>:119: FutureWarning: SparseDataset is deprecated and will be removed in late 2024. It has been replaced by the public classes CSRDataset and CSCDataset.

  For instance checks, use `isinstance(X, (anndata.experimental.CSRDataset, anndata.experimental.CSCDataset))` instead.
```

## #2487: Add token to codecov action
**PR:** #2487 | **Last activity:** 2024-02-08T00:43:08Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2487

As of v4 of codecov-action, it requires a token for uploading.

## #2480: Make xarray and sparse optional deps, lazy load criticism
**PR:** #2480 | **Last activity:** 2024-02-07T22:35:35Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2480

## #2478: Add support for Ray 2.8-2.9
**PR:** #2478 | **Last activity:** 2024-02-07T22:21:27Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2478

## #2475: Remove Pandas pin
**PR:** #2475 | **Last activity:** 2024-02-07T22:04:16Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2475

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2474: Temporarily remove cellxgene-census dependency, remove chex upperbound
**PR:** #2474 | **Last activity:** 2024-02-07T22:04:07Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-02-07 | **URL:** https://github.com/scverse/scvi-tools/pull/2474

See #2472 for more details. Opening a new PR as there were too many changes in the previous one.

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2469: Update to codecov-action v4
**PR:** #2469 | **Last activity:** 2024-02-06T17:09:55Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-06 | **URL:** https://github.com/scverse/scvi-tools/pull/2469

## #2466: Update tutorials head
**PR:** #2466 | **Last activity:** 2024-02-05T21:50:53Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-02-02 | **URL:** https://github.com/scverse/scvi-tools/pull/2466

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2463: Add scANVI fix tutorial to index
**PR:** #2463 | **Last activity:** 2024-02-01T18:55:45Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2463

## #2462: Bump version to 1.1.0
**PR:** #2462 | **Last activity:** 2024-02-01T18:55:01Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-02-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2462

## #2328: Bump version to 1.1.0
**PR:** #2328 | **Last activity:** 2024-02-01T18:44:43Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2023-11-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2328

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

**@martinkim0:** Needs to rebase on #2330

## #2461: Scvi project
**PR:** #2461 | **Last activity:** 2024-02-01T14:26:15Z
**State:** closed | **Author:** @yoavnahum21 | **Comments:** 0 | **Created:** 2024-02-01 | **URL:** https://github.com/scverse/scvi-tools/pull/2461

## #2458: Update codecov and readthedocs yaml
**PR:** #2458 | **Last activity:** 2024-01-31T23:53:54Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-31 | **URL:** https://github.com/scverse/scvi-tools/pull/2458

## #2457: Remove unused files
**PR:** #2457 | **Last activity:** 2024-01-31T23:50:37Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-31 | **URL:** https://github.com/scverse/scvi-tools/pull/2457

## #2455: Add macos m1 test workflow
**PR:** #2455 | **Last activity:** 2024-01-31T23:07:01Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-31 | **URL:** https://github.com/scverse/scvi-tools/pull/2455

## #2453: Update tutorials head
**PR:** #2453 | **Last activity:** 2024-01-31T23:03:57Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-31 | **URL:** https://github.com/scverse/scvi-tools/pull/2453

## #2450: Remove black and flake8 as deps
**PR:** #2450 | **Last activity:** 2024-01-30T18:15:14Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-30 | **URL:** https://github.com/scverse/scvi-tools/pull/2450

Black and flake8 have been replaced by ruff pre-commit

## #2446: Fix reinitialization error in GIMVI
**PR:** #2446 | **Last activity:** 2024-01-29T17:38:38Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-26 | **Labels:** cuda tests | **URL:** https://github.com/scverse/scvi-tools/pull/2446

Fixes #2273. Error occurs when re-initializing GIMVI with the same spatial dataset due to the following code in `GIMVI.__init__` that in-place modified an `.obs` column:
```
adata_seq_n_batches = sum_stats[0]["n_batch"]
adata_spatial.obs[
    self.adata_managers["spatial"]
    .data_registry[REGISTRY_KEYS.BATCH_KEY]
    .attr_key
] += adata_seq_n_batches
```
This was necessary as the spatial batches and GEX batches were 0-indexed, but we wanted to distinguish between them. The fix checks whether the obs column's minimum is 0, and if so, we add the offset. Otherwise, we don't, since that means the column was updated before within the same session.

## #2431: Switch to new typing
**PR:** #2431 | **Last activity:** 2024-01-25T23:44:47Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 12 | **Created:** 2024-01-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2431

Closes #2432

**@martinkim0 on `scvi/data/fields/_base_field.py`:** ```suggestion
    def view_state_registry(self, state_registry: dict) -> rich.table.Table | None:
```

**@martinkim0 on `scvi/data/fields/_dataframe_field.py`:** ```suggestion
    def view_state_registry(self, _state_registry: dict) -> rich.table.Table | None:
```

**@martinkim0 on `scvi/data/fields/_dataframe_field.py`:** ```suggestion
    def view_state_registry(self, state_registry: dict) -> rich.table.Table | None:
```

**@martinkim0 on `scvi/data/fields/_layer_field.py`:** ```suggestion
    def view_state_registry(self, _state_registry: dict) -> rich.table.Table | None:
```

**@martinkim0 on `scvi/data/fields/_mudata.py`:** ```suggestion
    def view_state_registry(self, state_registry: dict) -> rich.table.Table | None:
```

**@martinkim0 on `scvi/data/fields/_uns_field.py`:** ```suggestion
    def view_state_registry(self, _state_registry: dict) -> rich.table.Table | None:
```

**@martinkim0 on `scvi/external/scar/_model.py`:** ```suggestion
        ambient_profile: str | np.ndarray | pd.DataFrame | torch.Tensor | None = None,
```

**@martinkim0 on `scvi/external/scar/_module.py`:** ```suggestion
        Callable used to ensure positivity of the variational distributions' variance.
```

**@martinkim0 on `scvi/model/base/_differential.py`:** ```suggestion
from typing import Literal
```

**@martinkim0 on `scvi/model/base/_pyromixin.py`:** ```suggestion
```

**@martinkim0 on `scvi/train/_callbacks.py`:** ```suggestion
        * `:class:`~scvi.train._callbacks.MetricCallable`: A function that takes in a
```

**@martinkim0 on `scvi/train/_callbacks.py`:** ```suggestion
MetricCallable = callable[[BaseModelClass], float]
```

## #2408: Copy cookiecutter release workflow
**PR:** #2408 | **Last activity:** 2024-01-25T23:24:52Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2408

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

## #2444: Change workflow names
**PR:** #2444 | **Last activity:** 2024-01-25T23:23:33Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-25 | **Labels:** all tests, prerelease tests | **URL:** https://github.com/scverse/scvi-tools/pull/2444

## #2443: Update workflow for pushes
**PR:** #2443 | **Last activity:** 2024-01-25T23:07:31Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-25 | **Labels:** all tests | **URL:** https://github.com/scverse/scvi-tools/pull/2443

## #2441: Update workflows
**PR:** #2441 | **Last activity:** 2024-01-25T22:38:37Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-25 | **Labels:** all tests | **URL:** https://github.com/scverse/scvi-tools/pull/2441

## #2438: Add label triage to cuda, private test workflows
**PR:** #2438 | **Last activity:** 2024-01-25T21:30:51Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-01-25 | **Labels:** all tests | **URL:** https://github.com/scverse/scvi-tools/pull/2438

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2437: Switch cuda docker image tag
**PR:** #2437 | **Last activity:** 2024-01-25T19:25:48Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2437

## #2435: Upgrade actions to setup-python v5
**PR:** #2435 | **Last activity:** 2024-01-25T18:37:30Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-25 | **URL:** https://github.com/scverse/scvi-tools/pull/2435

## #2428: Clean up tests and code
**PR:** #2428 | **Last activity:** 2024-01-23T19:16:42Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-23 | **URL:** https://github.com/scverse/scvi-tools/pull/2428

## #2425: Fix hub model test names
**PR:** #2425 | **Last activity:** 2024-01-22T23:09:23Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-22 | **URL:** https://github.com/scverse/scvi-tools/pull/2425

## #2422: Add clearer error message to `poisson_gene_selection`
**PR:** #2422 | **Last activity:** 2024-01-19T19:48:16Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2422

Closes #2399

## #2418: Check build on PR to backport branches
**PR:** #2418 | **Last activity:** 2024-01-19T02:07:17Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-01-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2418

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2416: Update workflows
**PR:** #2416 | **Last activity:** 2024-01-19T01:21:58Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-19 | **URL:** https://github.com/scverse/scvi-tools/pull/2416

## #2378: Add support for S3 in `HubModel`
**PR:** #2378 | **Last activity:** 2024-01-19T01:18:40Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 2 | **Created:** 2024-01-05 | **URL:** https://github.com/scverse/scvi-tools/pull/2378

- [x] Add `pull_from_s3` method to initialize a `HubModel`
- [x] Allow different ways of passing in credentials
- [x] Add public test files to s3 bucket
- [x] Add tests
- [x] Add push to s3 method
- [x] Authenticate AWS in GitHub actions

**@canergen:** Working. It would be good to check cache_dir exists and otherwise create it.

**@canergen (review, approved):** LGTM

## #2413: Add workflow for private tests
**PR:** #2413 | **Last activity:** 2024-01-18T21:20:40Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2413

## #2410: Change release checklist
**PR:** #2410 | **Last activity:** 2024-01-18T19:09:14Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2410

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2409: Auto backport of pr 2408 on 1.1.x
**PR:** #2409 | **Last activity:** 2024-01-18T18:17:21Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2409

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

## #2406: Add write permissions to release workflow
**PR:** #2406 | **Last activity:** 2024-01-18T18:06:07Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2406

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

## #2404: Remove pypi token from workflow
**PR:** #2404 | **Last activity:** 2024-01-18T17:55:24Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2404

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

## #2402: Update tutorials head
**PR:** #2402 | **Last activity:** 2024-01-18T17:50:18Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2402

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

## #2400: Bump version to 1.1.0rc2
**PR:** #2400 | **Last activity:** 2024-01-18T17:26:11Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-18 | **URL:** https://github.com/scverse/scvi-tools/pull/2400

## #2395: Fix repr for custom distributions, add optional constraint
**PR:** #2395 | **Last activity:** 2024-01-17T22:48:21Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2395

Fixes #2392

`NegativeBinomial` and `ZeroInflatedNegativeBinomial` would raise an ambiguous `ValueError` when the following conditions were met:

- `scale` not passed in and thus defaulted to `None`
- `log_prob` called on a tensor not within support

This caused an error on [this line](https://github.com/pytorch/pytorch/blob/main/torch/distributions/distribution.py#L316) when calling [`__repr__`](https://github.com/pytorch/pytorch/blob/main/torch/distributions/distribution.py#L332) since `self.scale` evaluated to `None`.

Another issue was that `validate_args` could not be `True` when any optional parameters are left as `None`. Fixed with an optional constraint wrapper.

## #2396: Switch from `optax.additive_weight_decay` to `optax.add_decayed_weights`
**PR:** #2396 | **Last activity:** 2024-01-17T21:43:43Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-17 | **URL:** https://github.com/scverse/scvi-tools/pull/2396

Fixes #2394.

See discussion detailing that both functions are equivalent, just that one has been deprecated and removed: https://github.com/google-deepmind/optax/issues/307

## #1608: Basic JaxPEAKVI class
**PR:** #1608 | **Last activity:** 2024-01-11T22:01:18Z
**State:** closed | **Author:** @RK900 | **Comments:** 27 | **Created:** 2022-07-18 | **Labels:** jax | **URL:** https://github.com/scverse/scvi-tools/pull/1608

Partially addresses #1578

**@justjhong on `scvi/module/_jaxpeakvae.py`:** You should check if this is the same value as the BCELoss used in the torch implementation. From what I understand the default on BCELoss is a scaled (mean) version of the negative log likelihood of a binomial. The scaling matters here bc it's being combined with the KL term.

**@justjhong on `scvi/module/_jaxpeakvae.py`:** Should have a separate decoder here instead of sharing with JaxSCVI since we don't need the variance parameters. Additionally you can add the sigmoid activation at the end of the neural net to get the proper output.

**@justjhong on `scvi/module/_jaxpeakvae.py`:** Also the leakyrelu activation is used in both the encoder and decoder. You should be able to add that to both of these. If it's easier just rewrite a new Encoder class as well.

**@justjhong on `scvi/module/_jaxpeakvae.py`:** softmax is not the same as sigmoid activation. I don't think this is equivalent to the torch impl.

**@justjhong (review, dismissed):** good start, but need to be very sure the model is implemented in parallel with the torch implementation. Implementing get_latent should help test this.

**@RK900 on `scvi/module/_jaxpeakvae.py`:** https://optax.readthedocs.io/en/latest/api.html?highlight=binary#optax.sigmoid_binary_cross_entropy

Do we want to use optax for these sorts of things?

**@justjhong on `scvi/module/_jaxpeakvae.py`:** that's fine as long as the sign and normalization match torch's

**@RK900:** <img width="412" alt="Screen Shot 2022-07-28 at 8 08 49 PM" src="https://user-images.githubusercontent.com/16495330/181676514-c7e78366-97a0-4a81-ba4d-f740bb29c220.png">

Latent space from JPVI, matching the one from the [PeakVI tutorial](https://docs.scvi-tools.org/en/0.15.1/tutorials/notebooks/PeakVI.html)

**@justjhong on `scvi/model/_jaxpeakvi.py`:** change to f string
e.g. f"n_hidden: {n_hidden}"

**@justjhong on `scvi/module/_jaxpeakvae.py`:** this should be named something specific to peakVI, same with FlaxDecoder below

**@justjhong on `scvi/module/_jaxpeakvae.py`:** move common generic components out to a new file similar to _base_components.py. Different file which indicates it contains jax modules.

**@justjhong on `scvi/module/_jaxpeakvae.py`:** i don't think this log normalization happens in peakvae, if you want it it can be a hyperparameter

**@justjhong on `scvi/module/_jaxpeakvae.py`:** it's clear now that a jax analog to FCLayers will be useful. Doesn't have to be done in this PR but something to think about for the next one.

**@justjhong on `scvi/module/_jaxpeakvae.py`:** do we need n_input if it's inferred? Seems like we just need n_output to be defined for every instance

**@justjhong on `scvi/module/_jaxpeakvae.py`:** dropout is deterministically set to 0 in peakvae, we can just remove this? same with dropout2

**@justjhong on `scvi/module/_jaxpeakvae.py`:** provide more descriptive names given that these are not sequential like the names would suggest otherwise

**@justjhong on `scvi/module/_jaxpeakvae.py`:** i think this should only be 2 layers by default

**@justjhong on `scvi/module/_jaxpeakvae.py`:** can we make this an optional encoder with the `model_depth` kwarg

**@justjhong on `tests/models/test_models.py`:** use fixture

**@justjhong (review, commented):** latent space is looking good! some comments on more discrepancies with the torch implementation. Doesn't have to have full functionality, but the least we can do is get the defaults right. Another necessary check is to ensure the elbo values are in the same range as the torch implementation.

**@RK900 on `scvi/module/_jaxpeakvae.py`:** Moved it to _base_components

**@RK900 on `tests/models/test_models.py`:** I'm gonna refactor these tests in a separate PR, I think I can add fixtures for the scvi tests as well

**@RK900 on `scvi/module/_jaxpeakvae.py`:** I think we should keep it as a parameter that can be set in the JaxPEAKVI interface

**@RK900 on `scvi/module/_jaxpeakvae.py`:** In peakvi the default dropout is 0.1

**@RK900 on `scvi/module/_jaxpeakvae.py`:** I think we still need it for the Decoder

**@RK900 on `scvi/module/_jaxpeakvae.py`:** I think we need all of these layers, one for x and one for batch

**@justjhong on `scvi/module/_jaxpeakvae.py`:** This is only true in the encoder, for the decoder its set to 0: https://github.com/scverse/scvi-tools/blob/master/scvi/module/_peakvae.py#L62

## #2361: Can criticism indices
**PR:** #2361 | **Last activity:** 2024-01-11T00:03:13Z
**State:** merged | **Author:** @canergen | **Comments:** 8 | **Created:** 2023-12-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2361

-   [X ] Closes #2340
-   [X] Tests added and passed if fixing a bug or adding a new feature
-   [X] All code checks passed
-   [X] Added type annotations to new arguments/methods/functions
-   [x] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [x] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

**@canergen:** @martinkim0 Fixed indices in criticism.

**@martinkim0:** Just needs a `from __future__ import annotations` at the top of the file for Python 3.9

**@martinkim0 on `tests/criticism/test_criticism.py`:** We should also keep a call to `get_ppc_with_samples` without passing in `indices`.

**@martinkim0 (review, commented):** LGMT, one minor comment and needs a release note

**@martinkim0 on `docs/release_notes/index.md`:** ```suggestion
-   Add `indices` argument to {class}`scvi.criticism.PosteriorPredictiveCheck` to run metrics on a subset of the data {pr}`2361`.
```
This should also be in the "Added" section.

**@martinkim0:** I'm still confused as to whether criticism metrics should use `model.adata` or the user-inputted `adata`. I feel like it should default to `model.adata` if `adata` is not given, but otherwise should use `adata` for all computations after validating that it is compatible with the model.

**@canergen:** @watiss You were opposed about a default to model.adata. We should then check that model.adata is not minified, in which case the default doesn't make sense.

**@martinkim0 on `docs/release_notes/index.md`:** Did you mean to resolve this?

## #2382: Add `save` method to `HubModel` and `HubMetadata`
**PR:** #2382 | **Last activity:** 2024-01-09T17:21:49Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-01-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2382

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2377: Clean up posterior predictive sample methods
**PR:** #2377 | **Last activity:** 2024-01-09T17:21:26Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 1 | **Created:** 2024-01-04 | **URL:** https://github.com/scverse/scvi-tools/pull/2377

- Remove unused `library_size` argument (could add this back later once it is implemented) in `VAE.sample`
- Add typing and additional documentation in `VAE.sample`
- Clean up tensor shape annotations in `VAE.sample` and `RNASeqMixin.posterior_predictive_sample`
- Use Python 3.9+ annotations in `scvi.model.base._rnamixin`
- Clean up code in `RNASeqMixin.posterior_predictive_sample`

**@martinkim0:** meeseeksdev backport to 1.1.x

## #2381: Manually update ruff pre-commit
**PR:** #2381 | **Last activity:** 2024-01-08T19:56:13Z
**State:** merged | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2381

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label

## #2380: Manually update ruff pre-commit
**PR:** #2380 | **Last activity:** 2024-01-08T19:41:16Z
**State:** closed | **Author:** @martinkim0 | **Comments:** 0 | **Created:** 2024-01-08 | **URL:** https://github.com/scverse/scvi-tools/pull/2380

-   [ ] Closes #xxxx (Replace xxxx with the GitHub issue number)
-   [ ] Tests added and passed if fixing a bug or adding a new feature
-   [ ] All code checks passed
-   [ ] Added type annotations to new arguments/methods/functions
-   [ ] Added an entry in the latest `docs/release_notes/index.md` file if fixing a bug or adding a new feature
-   [ ] If the changes are patches for a version, I have added the `on-merge: backport to x.x.x` label
