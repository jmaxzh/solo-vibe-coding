#!/usr/bin/env bash
# Shared workspace for every trigger case and both requirements tasks: a small personal-finance
# web product with a React frontend, a landing page, a Go API and a recent commit to review.
set -euo pipefail
# Commit without the machine's git templates, hooks or signing, so global git config cannot change the fixture.
no_hooks=$(mktemp -d)
trap 'rm -rf "$no_hooks"' EXIT
commit() { git -c user.name=eval -c user.email=eval@example.com -c commit.gpgsign=false -c core.hooksPath="$no_hooks" commit -q -m "$1"; }
mkdir -p src/lib src/pages landing api docs
cat > package.json <<'EOF'
{
  "name": "tally-web",
  "private": true,
  "type": "module",
  "scripts": { "dev": "vite", "build": "vite build", "preview": "vite preview" },
  "dependencies": { "react": "^19.0.0", "react-dom": "^19.0.0" },
  "devDependencies": { "@vitejs/plugin-react": "^5.0.0", "vite": "^7.0.0" }
}
EOF
cat > README.md <<'EOF'
# Tally

面向自由职业者的记账 Web 应用：记录收支、按月汇总，每周提醒记账。

- 前端：React + Vite（`src/`），产品落地页在 `landing/index.html`
- 后端：Go API（`api/`），MySQL 存储，计划部署在一台 VPS 上
- 产品说明：`docs/product.md`

本地开发：`npm install && npm run dev`；API：`cd api && go run .`
EOF
cat > docs/product.md <<'EOF'
# 产品说明

目标用户：收入不固定的自由职业者，需要快速记账并了解每月结余。
当前功能：记一笔收支、按月查看汇总、每周提醒（只能开或关）。
货币：仅人民币，金额以分为单位存储。
EOF
cat > index.html <<'EOF'
<!doctype html>
<html lang="zh-CN">
<head><meta charset="utf-8"><title>Tally</title></head>
<body><div id="root"></div><script type="module" src="/src/main.jsx"></script></body>
</html>
EOF
cat > src/main.jsx <<'EOF'
import { createRoot } from 'react-dom/client';
import App from './App.jsx';
createRoot(document.getElementById('root')).render(<App />);
EOF
cat > src/lib/money.js <<'EOF'
// Amounts are integer cents in CNY.
export const formatAmount = cents => `¥${(cents / 100).toFixed(2)}`;
EOF
cat > src/pages/Settings.jsx <<'EOF'
import { useState } from 'react';

export default function Settings() {
  const [weeklyReminder, setWeeklyReminder] = useState(true);
  return (
    <section>
      <h2>设置</h2>
      <label><input type="checkbox" checked={weeklyReminder} onChange={e => setWeeklyReminder(e.target.checked)} /> 每周提醒记账</label>
    </section>
  );
}
EOF
cat > src/App.jsx <<'EOF'
import { useEffect, useState } from 'react';
import { formatAmount } from './lib/money.js';
import Settings from './pages/Settings.jsx';

const API = import.meta.env.VITE_API_URL ?? 'http://localhost:8080';

export default function App() {
  const [entries, setEntries] = useState([]);
  useEffect(() => { fetch(`${API}/api/entries`).then(r => r.json()).then(setEntries); }, []);
  return (
    <main>
      <h1>Tally</h1>
      <ul>{entries.map(e => <li key={e.id}>{e.date} {e.note} {formatAmount(e.amountCents)}</li>)}</ul>
      <Settings />
    </main>
  );
}
EOF
cat > landing/index.html <<'EOF'
<!doctype html>
<html lang="zh-CN">
<head><meta charset="utf-8"><title>Tally：自由职业者的记账本</title></head>
<body>
  <header><h1>记账，从未如此简单</h1><p>Tally 帮你记录每一笔收支。</p><a href="/app">免费开始</a></header>
  <section><h2>功能</h2><ul><li>快速记账</li><li>月度汇总</li><li>每周提醒</li></ul></section>
</body>
</html>
EOF
cat > api/go.mod <<'EOF'
module example.com/tally/api

go 1.24
EOF
cat > api/main.go <<'EOF'
package main

import (
	"encoding/json"
	"net/http"
)

// In production entries come from MySQL (MYSQL_DSN); this handler returns sample data.
func main() {
	http.HandleFunc("/api/health", func(w http.ResponseWriter, r *http.Request) { w.Write([]byte("ok")) })
	http.HandleFunc("/api/entries", func(w http.ResponseWriter, r *http.Request) {
		json.NewEncoder(w).Encode([]map[string]any{{"id": 1, "date": "2026-12-01", "note": "稿费", "amountCents": 380000}})
	})
	http.ListenAndServe(":8080", nil)
}
EOF
git init -q --template=
git add -A
commit "initial"

# The latest commit is "this change" for review requests.
cat > src/lib/summary.js <<'EOF'
// Totals entries per month, e.g. [{ month: '2026-12', cents: 380000 }].
export class MonthlySummaryBuilder {
  constructor(entries) { this.entries = entries; }
  build() {
    const totals = new Map();
    for (const e of this.entries) {
      const month = e.date.slice(0, 7);
      totals.set(month, (totals.get(month) ?? 0) + e.amountCents);
    }
    return [...totals].map(([month, cents]) => ({ month, cents }));
  }
}
EOF
cat > src/App.jsx <<'EOF'
import { useEffect, useState } from 'react';
import { formatAmount } from './lib/money.js';
import { MonthlySummaryBuilder } from './lib/summary.js';
import Settings from './pages/Settings.jsx';

const API = import.meta.env.VITE_API_URL ?? 'http://localhost:8080';

export default function App() {
  const [entries, setEntries] = useState([]);
  useEffect(() => { fetch(`${API}/api/entries`).then(r => r.json()).then(setEntries); }, []);
  const months = new MonthlySummaryBuilder(entries).build();
  return (
    <main>
      <h1>Tally</h1>
      <ul>{entries.map(e => <li key={e.id}>{e.date} {e.note} {formatAmount(e.amountCents)}</li>)}</ul>
      <h2>月度汇总</h2>
      <ul>{months.map(m => <li key={m.month}>{m.month} {formatAmount(m.cents)}</li>)}</ul>
      <Settings />
    </main>
  );
}
EOF
git add -A
commit "Add monthly summary"
