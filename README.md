# SiDiDi

A base for spec-driven projects: a method to write the specs of an application, with requirements in the EARS syntax.

## Contents

- `starter/`: the starting files of a project, independent of any project.
  - `AGENTS.md`: a template of the instructions for the agents of the project.
  - `.claude/rules/`: the rules that Claude Code loads in the project, one file per rule.
  - `.claude/skills/`: the Claude Code skills of the steps of the guide, `write-spec`, `review-spec`, `validate-spec`, `implement-spec` and `conformance-review`. Each one applies its step of `specs/guide.md` and does not restate it.
  - `specs/guide.md`: what a spec is, and how it is written, reviewed and validated, and leads to the code.
  - `specs/glossary.md`: a template of the glossary, for the terms specific to the project.
  - `specs/structural/`, `specs/domain/`: one folder per family of spec, each with the template of its family, `_template.md`.
  - `design-system/README.md`: a template of the design system, whose elements the specs name.

## Start a project

1. Copy the contents of `starter/` to the root of the new project.
2. Fill in the placeholders of `AGENTS.md` and `design-system/README.md`.
3. Add the terms specific to the project to `specs/glossary.md`.

## Check the starter

`scripts/check_refs.py` checks that every path that the Markdown files of `starter/` cite exists in `starter/`, as it will at the root of a new project:

```powershell
python scripts/check_refs.py starter
```

It lists each missing reference, and exits with the code 1 when there is one.

## Lint the Markdown files

`.markdownlint-cli2.jsonc` configures markdownlint-cli2 for the whole repository: every rule with its default settings, except the line length.

```powershell
npx markdownlint-cli2 "**/*.md"
```
