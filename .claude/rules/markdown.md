---
paths:
  - "**/*.md"
---

# Markdown

Before committing a change that touches a Markdown file, lint every Markdown file of the repository with markdownlint-cli2, which reads `.markdownlint-cli2.jsonc`, and fix what it reports until it reports nothing:

```shell
npx markdownlint-cli2 "**/*.md"
```
