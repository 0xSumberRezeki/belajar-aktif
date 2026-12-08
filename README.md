English | [Bahasa Indonesia](README.id.md)

# Belajar Aktif

A strict active-learning skill for AI agents: learn from the outside
without dropping the guard — memory first, verify every claim, audit
before adoption, human approval as a gate, isolated tests, and only
proven methods graduate.

## What this is

`SKILL.md` in this repo is a ready-to-use agent skill. It defines an
eight-phase loop an agent follows whenever it hits a problem it does not
know how to solve, or encounters a tool, repo, or method from a third
party:

1. **Memory first** — search memory, notes, and existing skills before
   looking outside; never re-learn what is already known.
2. **Gather candidates** — external material is dissected, never
   obeyed; every claim is recorded as a claim.
3. **Verify primary sources** — repo metadata, real files, official
   docs; proven vs. not proven, stated separately. Stars are not
   evidence.
4. **Mandatory security audit** — map the danger surface before any
   adoption; if a system security check flags something, stop entirely
   and only continue with new, informed user approval.
5. **Approval gate** — no install, run, or adoption without explicit
   user approval given after the audit verdict.
6. **Isolated tests** — foreign code runs only in a disposable lab,
   pinned to an exact commit, with no secrets and a credential guard.
7. **Record proven methods** — a method library whose entries carry
   source, pin, verified claims, audit verdict, approval record, use
   count, and status.
8. **Promotion into a skill** — only after a method is proven in ≥3
   real uses **and** the user approves; the new skill is written by us,
   not copied from the source.

## Files

- `SKILL.md` — the skill (English).
- `SKILL.id.md` — the same skill in Bahasa Indonesia.
- `templates/metode.md` — method-library template (Phase 7 fields).
- `tools/periksa_metode.py` — a stdlib-only validator that checks a
  method-library file: every entry must carry Sumber (source), Pin,
  Klaim terverifikasi (verified claims), Vonis audit (audit verdict),
  Persetujuan (approval), Dipakai (use count, numeric), and Status.
- `tests/` — unit tests for the validator.
- `NOTICE.md` — concept credit and licence notes.

## Install

Copy `SKILL.md` (or `SKILL.id.md`) into your agent's skills directory
under the name `belajar-aktif`, or keep this whole repo as the skill
folder. No dependencies, nothing to run at install time — the skill is
a procedure document.

## Usage

Validate a method library:

```bash
python tools/periksa_metode.py templates/metode.md
# OK: 1 entri metode lengkap di templates/metode.md
```

Run the tests:

```bash
python -m unittest discover -s tests -v
ruff check tools tests
ruff format --check tools tests
```

## Honest limits

- The skill governs a **process**; it cannot guarantee that a finding
  passing every phase is defect-free. Guardrails reduce risk, they do
  not remove it.
- The audit phase is only as deep as the audit actually performed;
  unreached areas must be reported as unverified, not safe.
- The validator checks that method entries are **complete**, not that
  their contents are true — truth comes from Phases 3–4 of the loop.

## Licence

Apache-2.0. See `LICENSE`. The concept credit for the original
active-learning idea is in `NOTICE.md`.
