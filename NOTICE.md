# NOTICE

## Concept credit

The general concept behind this skill — an AI agent that actively
learns when it gets stuck, then records the methods that proved
themselves — was inspired by the `muse-active-learning` skill by
**shuo4476-ship-it**, published under the MIT License:

- Repository: https://github.com/shuo4476-ship-it/muse-active-learning

## What is ours

Everything in this repository was written from scratch by SumberRezeki
Labs. No text, file, or code was copied from the repository above. The
following are our own additions and do not come from the original
concept:

- the eight-phase ordering with memory-first and primary-source
  verification phases,
- the mandatory security audit and the full-stop rule when a system
  security check flags a result or an operation,
- the human approval gate (ACC) that only opens after the audit
  verdict, and the rule that earlier approvals do not cover newly
  discovered risks,
- the isolated-lab test conditions (exact commit pin, no secrets,
  credential guard),
- the method-library entry format, its validator tool, and the
  ≥3-real-uses rule for promotion into a skill,
- the hard prohibitions list (no self-modification of global rules, no
  unattributed memory, no install-by-link, no running found code on the
  main machine).

## Licence

This repository is licensed under Apache-2.0 (see `LICENSE`). The MIT
credit above is a concept attribution; it does not change the licence
of this repository, because nothing here is derived from that
repository's text or code.
