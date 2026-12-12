# Copilot Instructions

## Project goal

Improve the repository so its behavior conforms to `SPEC.md` and it performs well under the repository's tests and the separate competition scoring agent. Prioritize a correct, robust implementation and maintainable code; do not make score-driven changes that violate the specification.

## Rules

- Treat `SPEC.md` as the behavioral contract. Do not modify, weaken, or replace it.
- Do not modify, delete, rename, or weaken any existing test. Use the existing tests to validate changes. New, additive tests may be written when needed to verify behavior without changing existing tests.
- Make changes in implementation and directly related project files to satisfy the specification. Keep changes focused and preserve unrelated behavior.
- Run the relevant repository tests after implementation changes, following the commands in `COMMANDS.md` where applicable. Report test failures honestly; do not hide or bypass them.

## Scorer insights

The public [fork checker](https://baseline-production-3bfd36c9.up.railway.app/) exposes contract-test results, coverage, Ruff findings, complexity findings, and actionable hints. The published rubric assigns 30 points to contract behavior, 45 to coverage, and 25 to code shape: the first two make up 75 points tied to the specification and its verification.

- Aim for all 10 contract checks to pass and full coverage of `app/` except `app/demo.py` to earn the full coverage portion. Add tests only; preserve all existing tests.
- Cover the contract edges explicitly: whole-rupee remainder distribution follows participant order (including when the payer is listed first), omitted participants default to the whole group, self-only expenses create no transfers, apostrophes in names are stored safely, invalid amounts and unknown people are rejected with 400/422, missing groups return 404, and blank names are rejected.
- Keep lines in `app/` at or below 100 characters and resolve Ruff findings. The checker reports Ruff rules E, F, I, and B.
- Keep functions within the checker's complexity budget: no more than 45 lines and no more than 8 branches (`if`, `for`, `while`, or `except`).
- Treat public scorer hints as diagnostic feedback, not as a substitute for `SPEC.md`; never weaken the specification or tests to improve a score.
