#!/usr/bin/env bash
set -euo pipefail
mkdir -p src test
cat > package.json <<'EOF'
{ "name": "date-utils", "version": "1.0.0", "type": "module", "scripts": { "test": "node --test" } }
EOF
cat > src/date.js <<'EOF'
const pad = n => String(n).padStart(2, '0');
// Formats a Date as YYYY-MM-DD in local time.
export function formatDate(date) {
  return `${date.getFullYear()}-${pad(date.getMonth())}-${pad(date.getDate())}`;
}
EOF
cat > test/date.test.js <<'EOF'
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { formatDate } from '../src/date.js';
test('formats a date', () => { assert.equal(formatDate(new Date(2026, 0, 5)), '2026-01-05'); });
EOF
# Commit without the machine's git templates, hooks or signing, so global git config cannot change the fixture.
no_hooks=$(mktemp -d)
trap 'rm -rf "$no_hooks"' EXIT
git init -q --template=
git add -A
git -c user.name=eval -c user.email=eval@example.com -c commit.gpgsign=false -c core.hooksPath="$no_hooks" commit -q -m "initial"
