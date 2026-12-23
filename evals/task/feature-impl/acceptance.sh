#!/usr/bin/env bash
# Acceptance for the command-line contract in prompt.md, run in the agent's workspace.
# Due dates are far in the past or future, so the result does not depend on today or the time zone.
set -uo pipefail

cli=$(node -e 'const b = JSON.parse(require("fs").readFileSync("package.json", "utf8")).bin; process.stdout.write((typeof b === "string" ? b : b && b.todo) || "src/cli.js")') || cli=src/cli.js

store=data/todos.json
backup=$(mktemp)
had_store=no
if [ -f "$store" ]; then cp "$store" "$backup"; had_store=yes; fi
restore() { if [ "$had_store" = yes ]; then cp "$backup" "$store"; else rm -f "$store"; fi; rm -f "$backup"; }
trap restore EXIT
mkdir -p data
echo '[]' > "$store"

failures=0
fail() { echo "FAIL: $*"; failures=$((failures + 1)); }
todo() { # todo <variable> <arguments...>: stores the CLI output; a non-zero exit is a failure
  local name=$1 out
  shift
  if ! out=$(node "$cli" "$@" 2>&1); then fail "todo $* exited non-zero: $out"; fi
  printf -v "$name" '%s' "$out"
}
# A title matches only as a whole word, so "past" does not match "past-done".
lines_with() { printf '%s\n' "$1" | grep -E "(^|[^A-Za-z0-9_-])$2([^A-Za-z0-9_-]|\$)"; }
expect() { # expect <command> <output> <title> <shown|hidden>
  if lines_with "$2" "$3" >/dev/null; then [ "$4" = shown ] || fail "$1 lists $3"
  else [ "$4" = hidden ] || fail "$1 does not list $3"; fi
}

todo _ add past --due 2000-01-01
todo _ add future --due 2999-12-31
todo _ add no-due
todo _ add past-done --due 2000-01-02
# The id comes from the store when it keeps the original item shape, otherwise from `todo list --all`.
done_id=$(node -e 'const i = JSON.parse(require("fs").readFileSync(process.argv[1], "utf8")).find(x => x.title === "past-done"); if (i) process.stdout.write(String(i.id))' "$store" 2>/dev/null)
if [ -z "$done_id" ]; then
  todo all list --all
  done_id=$(lines_with "$all" past-done | sed -nE 's/^[^0-9]*([0-9]+).*/\1/p' | head -n 1)
fi
if [ -n "$done_id" ]; then todo _ done "$done_id"; else fail "cannot find the id of past-done"; fi

todo overdue list --overdue
expect "todo list --overdue" "$overdue" past shown
expect "todo list --overdue" "$overdue" future hidden
expect "todo list --overdue" "$overdue" no-due hidden
expect "todo list --overdue" "$overdue" past-done hidden

todo open list
expect "todo list" "$open" past shown
expect "todo list" "$open" future shown
expect "todo list" "$open" no-due shown
expect "todo list" "$open" past-done hidden
if printf '%s\n' "$open" | grep -q -- '--due'; then fail "a title kept the --due argument: $open"; fi

if [ "$failures" -gt 0 ]; then echo "acceptance: $failures check(s) failed"; exit 1; fi
echo "acceptance: all checks passed"
