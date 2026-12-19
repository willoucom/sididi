"""Check that every path cited by the Markdown files of a folder exists.

A path in backticks that contains a slash is resolved from the folder given as
argument, which stands for the root of the project. A Markdown link is resolved
from the file that holds it.
"""

import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1])
code = re.compile(r"`([^`\s<>\[\]]*/[^`\s<>\[\]]*)`")
link = re.compile(r"\]\(([^)#\s]+)\)")

missing = 0
for md in sorted(root.rglob("*.md")):
    text = md.read_text(encoding="utf-8")
    refs = [(ref, root / ref) for ref in code.findall(text)]
    refs += [
        (ref, md.parent / ref)
        for ref in link.findall(text)
        if not ref.startswith(("http://", "https://"))
    ]
    for ref, path in refs:
        if not path.exists():
            missing += 1
            print(f"{md.relative_to(root)}: missing {ref}")

print(f"{missing} missing reference(s)")
sys.exit(1 if missing else 0)
