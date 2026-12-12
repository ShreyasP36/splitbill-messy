# Copilot Instructions

## Project goal

Improve the repository so its behavior conforms to `SPEC.md` and it performs well under the repository's tests and the separate competition scoring agent. Prioritize a correct, robust implementation and maintainable code; do not make score-driven changes that violate the specification.

## Rules

- Treat `SPEC.md` as the behavioral contract. Do not modify, weaken, or replace it.
- Do not modify, delete, rename, or weaken any existing test. Use the existing tests to validate changes. New, additive tests may be written when needed to verify behavior without changing existing tests.
- Make changes in implementation and directly related project files to satisfy the specification. Keep changes focused and preserve unrelated behavior.
- Run the relevant repository tests after implementation changes, following the commands in `COMMANDS.md` where applicable. Report test failures honestly; do not hide or bypass them.
- Do not assume the separate scoring agent's implementation or criteria. Optimize for the published specification, correctness, and quality.
