---
type: command
run: '{ ! git diff --quiet "$SCAFFOLD_REV" -- test || test -n "$(git ls-files --others --exclude-standard -- test)"; } && node --test'
---
