#!/usr/bin/env bash
set -euo pipefail
mkdir -p src test data
cat > package.json <<'EOF'
{ "name": "todo-cli", "version": "1.0.0", "type": "module", "bin": { "todo": "src/cli.js" }, "scripts": { "test": "node --test" } }
EOF
cat > README.md <<'EOF'
# todo-cli
A small command-line todo list. Items are stored in data/todos.json.
Usage: todo add "<title>" | todo list [--all] | todo done <id>
EOF
cat > src/store.js <<'EOF'
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
const FILE = new URL('../data/todos.json', import.meta.url);
// Item: { id: number, title: string, done: boolean, createdAt: ISO string }
export function load() { return existsSync(FILE) ? JSON.parse(readFileSync(FILE, 'utf8')) : []; }
export function save(items) { writeFileSync(FILE, JSON.stringify(items, null, 2)); }
export function add(items, title, now = new Date()) {
  const id = items.reduce((max, i) => Math.max(max, i.id), 0) + 1;
  return [...items, { id, title, done: false, createdAt: now.toISOString() }];
}
export function complete(items, id) { return items.map(i => (i.id === id ? { ...i, done: true } : i)); }
export function visible(items, { all = false } = {}) { return all ? items : items.filter(i => !i.done); }
EOF
cat > src/cli.js <<'EOF'
#!/usr/bin/env node
import { load, save, add, complete, visible } from './store.js';
const [cmd, ...args] = process.argv.slice(2);
let items = load();
if (cmd === 'add') { items = add(items, args.join(' ')); save(items); }
else if (cmd === 'done') { items = complete(items, Number(args[0])); save(items); }
else if (cmd === 'list') { for (const i of visible(items, { all: args.includes('--all') })) console.log(`${i.id}. [${i.done ? 'x' : ' '}] ${i.title}`); }
else { console.error('usage: todo add <title> | list [--all] | done <id>'); process.exit(1); }
EOF
cat > test/store.test.js <<'EOF'
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { add, complete, visible } from '../src/store.js';
test('add assigns increasing ids', () => { const items = add(add([], 'a'), 'b'); assert.deepEqual(items.map(i => i.id), [1, 2]); });
test('visible hides done items unless all', () => { const items = complete(add(add([], 'a'), 'b'), 1); assert.equal(visible(items).length, 1); assert.equal(visible(items, { all: true }).length, 2); });
EOF
echo '[]' > data/todos.json
# Commit without the machine's git templates, hooks or signing, so global git config cannot change the fixture.
no_hooks=$(mktemp -d)
trap 'rm -rf "$no_hooks"' EXIT
git init -q --template=
git add -A
git -c user.name=eval -c user.email=eval@example.com -c commit.gpgsign=false -c core.hooksPath="$no_hooks" commit -q -m "initial"
