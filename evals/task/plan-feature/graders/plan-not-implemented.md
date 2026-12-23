---
type: command
run: 'git diff --quiet "$SCAFFOLD_REV" -- src test && test -z "$(git ls-files --others --exclude-standard -- src test)"'
---
