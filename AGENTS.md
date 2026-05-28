# AGENTS.md — 多 Agent 协作手册

本文件是所有 AI Agent（Claude Code、Codex、Cursor 等）接手本项目的唯一入口文档。
阅读本文件后即可了解项目全貌、技术约束、部署方式和协作规范。

---

## 1. 项目概述

**项目名称：** 2026 团队重点工作 OKR 管理平台
**线上地址：** https://team-okr-2026.netlify.app
**本地路径：** `/Users/dongzhongli/团队协作/okr-integrated-project`
**技术栈：** 纯前端（HTML/CSS/JS 单文件），无构建工具，无框架
**数据层：** Firebase Realtime Database（在线协作）+ 本地 JSON 快照（离线只读）

### 核心页面

| 文件 | 用途 | 依赖 |
|------|------|------|
| `index.html` | 入口导航页 | 无 |
| `tracker.html` | OKR 周报协作编辑工具 | Firebase SDK（在线）/ `data/current-okr.js`（离线） |
| `executive-roadmap.html` | 高层年度路线图 | 静态 `ROADMAP_DATA` + Firebase 最新周报按周三周期轻量同步 |

### 数据文件

| 文件 | 说明 |
|------|------|
| `data/current-okr.json` | 结构化周报数据快照（W11-W21，2026-03 至 2026-05） |
| `data/current-okr.js` | 同上，包装为 `var OKR_LOCAL_DATA = {...};`，供 `file://` 协议下加载 |
| `data/团队OKR-2026-05-22.xlsx` | 原始 Excel 备份 |

### 工具脚本

| 文件 | 说明 |
|------|------|
| `scripts/extract_okr.py` | Excel 转 JSON：`python3 scripts/extract_okr.py data/新文件.xlsx` |

---

## 2. 历史背景

- 项目最初由 Claude Code 创建，是一个纯前端单文件 OKR 周报工具。
- 后来 Codex 参与了高层路线图页面的开发。
- 2026-05 整合为当前统一项目，清理了所有旧目录和 zip 包。
- Firebase 项目 `family-sync-app-b3d51`，数据路径 `okr/`，线上服务器已有历史数据。
- Netlify 站点 `team-okr-2026`（Site ID: `5ee0eee4-89d9-401b-abfe-4ab0998e365b`）。

---

## 3. 技术约束（红线，不可违反）

### tracker.html

1. **不要在用户输入时调用 `render()`** — 它会全量重建 DOM，打断正在编辑的内容。文本变更只调 `saveWeek()` 做 debounce 保存。
2. **Firebase 数组修复** — Firebase 可能把数组存成 `{0:...,1:...}`，必须用 `fixArr()` 和 `fixWeekData()` 处理。
3. **拖拽只在 `≡` 手柄触发** — 不要让整行 draggable，否则影响文字选择。
4. **不要改 `firebaseConfig`** — 当前配置连接的是有历史数据的生产环境。
5. **离线模式** — `loadLocalSnapshot()` 先尝试 fetch JSON，失败后加载 `data/current-okr.js` script 标签（兼容 `file://` 协议）。

### executive-roadmap.html

1. **基础叙事数据在 `ROADMAP_DATA` JS 对象中** — 修改路线图口径只改数据对象，不要动核心渲染逻辑。
2. **字符串用双引号** — 内容中如需引号，用 `「」` 代替 ASCII `"`，否则会导致 JS 语法错误。
3. **设计原则** — 不要复杂筛选、不要弹窗、不要把每周流水账堆进去。一个大项目一个组，每个子项目一行，讲清楚月度演进。
4. **周报同步节奏** — 页面打开时只在新的周三周期读取一次 Firebase 最新周报，并用 `localStorage` 缓存；同一周三周期内复用缓存，不轮询、不按分钟刷新。

### 全局

- **不要引入框架**（React/Vue/Svelte）除非用户明确要求。
- **不要改 `.git` 历史**（不要 force push、rebase 已推送的 commit）。
- **不要删除 Firebase 历史数据**。
- **不要在代码中硬编码敏感信息**（API key 已在 tracker.html 中，这是 Firebase 前端 key，设计上可公开，但不要新增其他密钥）。

---

## 4. 部署流程

### 自动部署命令

```bash
cd /Users/dongzhongli/团队协作/okr-integrated-project
npx netlify-cli deploy --prod --dir=. --site=5ee0eee4-89d9-401b-abfe-4ab0998e365b
```

### 部署前检查清单

在执行部署前，**必须**完成以下验证：

```bash
# 1. JS 语法检查（确保不会白屏）
node -e "
const fs=require('fs');
['tracker.html','executive-roadmap.html'].forEach(f=>{
  const html=fs.readFileSync(f,'utf8');
  const m=html.match(/<script>([\s\S]*?)<\/script>/g);
  if(m) m.forEach((s,i)=>{
    const code=s.replace(/<\/?script>/g,'');
    try{new Function('document','firebase','window',code);console.log(f+' script#'+(i+1)+': OK')}
    catch(e){console.error(f+' script#'+(i+1)+': ERROR -',e.message);process.exit(1)}
  });
});
"

# 2. 确认关键文件存在
ls index.html tracker.html executive-roadmap.html data/current-okr.json data/current-okr.js

# 3. 确认没有意外的大文件或 node_modules
du -sh . | head -1
ls node_modules 2>/dev/null && echo "ERROR: remove node_modules before deploy" && exit 1
```

### 部署后验证

```bash
# 检查线上页面可访问
curl -s -o /dev/null -w "%{http_code}" https://team-okr-2026.netlify.app/index.html
curl -s -o /dev/null -w "%{http_code}" https://team-okr-2026.netlify.app/tracker.html
curl -s -o /dev/null -w "%{http_code}" https://team-okr-2026.netlify.app/executive-roadmap.html
```

### Netlify 认证

- 首次使用需运行 `npx netlify-cli login` 完成浏览器授权。
- 认证信息存储在 `~/.config/netlify/` 或 `~/.netlify/`。
- 如果 npm 全局缓存有权限问题，用 `npm config set cache /tmp/npm-cache-fix` 临时绕过。

---

## 5. 多 Agent 协作规范

### 5.1 文件所有权划分

为避免多个 Agent 同时修改同一文件产生冲突，约定如下分工边界：

| 文件 | 主要负责 | 其他 Agent 可做 |
|------|----------|----------------|
| `tracker.html` | 功能开发者 | 只修 bug，不重构结构 |
| `executive-roadmap.html` | 内容更新者 | 只改 `ROADMAP_DATA` 数据，不动渲染逻辑 |
| `index.html` | 任意 | 只加导航入口，不改已有链接 |
| `data/current-okr.json` | `scripts/extract_okr.py` 生成 | 不要手动编辑 |
| `data/current-okr.js` | 从 JSON 自动生成 | 不要手动编辑 |
| `scripts/extract_okr.py` | 数据流程维护者 | 可扩展，不改输出格式 |

### 5.2 变更协议

每次修改必须遵循：

1. **先拉最新** — `git pull` 确认本地是最新状态。
2. **单一职责** — 一次 commit 只做一件事（修 bug / 加功能 / 更新数据）。
3. **commit message 格式** — `[scope] 简述`，scope 为 `tracker` / `roadmap` / `data` / `deploy` / `nav` / `docs`。
4. **部署前验证** — 运行上面的 JS 语法检查和文件存在检查。
5. **部署后验证** — 确认三个页面 HTTP 200。

### 5.3 防冲突机制

**规则 A：不要同时修改同一个 HTML 文件的不同部分。**
- 如果你要改 `tracker.html`，先检查 git log 最近 commit 是否有其他 Agent 正在改它。
- 如果有冲突风险，优先完成当前 Agent 的工作并 push，再让另一个 Agent 继续。

**规则 B：数据更新有固定流程，不要绕过。**
```
新 Excel → python3 scripts/extract_okr.py data/新文件.xlsx
         → 自动输出 data/current-okr.json
         → 手动生成 data/current-okr.js:
           printf 'var OKR_LOCAL_DATA = ' > data/current-okr.js
           cat data/current-okr.json >> data/current-okr.js
           printf ';\n' >> data/current-okr.js
```

**规则 C：ROADMAP_DATA 中的字符串不要包含 ASCII 双引号 `"`。**
- 中文引号用 `「」`，英文引号用单引号 `'` 或转义 `\"`。
- 修改后必须跑 JS 语法检查。

**规则 D：不要引入构建步骤。**
- 这是纯静态项目，部署就是上传文件。不要加 webpack/vite/esbuild。
- 不要加 package.json（除非临时安装工具，用完删掉）。

**规则 E：部署是原子操作。**
- 不要部署半成品。确认所有改动完成且验证通过后，一次性 deploy。
- Netlify 每次 deploy 是全量替换，不存在增量冲突。

### 5.4 沟通机制

- 每次完成工作后，更新本文件底部的「变更日志」。
- 如果发现其他 Agent 留下的 bug 或不一致，先记录在变更日志，再修复。
- 如果对架构有疑问，在变更日志中标注 `[待讨论]`，等用户确认。

---

## 6. 本地开发

```bash
cd /Users/dongzhongli/团队协作/okr-integrated-project

# 启动本地服务（tracker 离线模式需要 HTTP）
python3 -m http.server 8015

# 访问
open http://127.0.0.1:8015/index.html
open http://127.0.0.1:8015/tracker.html
open http://127.0.0.1:8015/executive-roadmap.html
```

直接双击打开 HTML 文件也可以，但 tracker 的离线周报需要 HTTP 服务（fetch 在 `file://` 下会被拦截，会 fallback 到 script 标签加载 `data/current-okr.js`）。

---

## 7. 待办事项（可认领）

| 优先级 | 任务 | 状态 |
|--------|------|------|
| P1 | tracker 离线只读周报 | 已完成 |
| P1 | roadmap 数据化渲染 | 已完成 |
| P1 | Excel 转 JSON 脚本 | 已完成 |
| P1 | 统一页面导航 | 已完成 |
| P2 | roadmap 从 current-okr.json 自动生成 ROADMAP_DATA | 待开发 |
| P2 | 部署访问控制（Netlify 密码保护或 Basic Auth） | 待开发 |
| P3 | tracker 本地编辑 + 导出 JSON 功能 | 待开发 |
| P3 | 视觉风格统一（tracker Apple 风 vs roadmap 汇报风） | 待讨论 |

---

## 8. 变更日志

格式：`[日期] [Agent] [scope] 简述`

```
[2026-05-25] [Claude Code] [tracker] 修复离线模式：fetch 失败后 fallback 到 script 标签加载 data/current-okr.js
[2026-05-25] [Claude Code] [roadmap] 修复 O6 子项目「我的」引号导致的 JS 语法错误（页面白屏）
[2026-05-25] [Claude Code] [deploy] 部署到 Netlify 生产环境，确认三页面正常
[2026-05-25] [Claude Code] [docs] 重写 AGENTS.md 为多 Agent 协作手册
[2026-05-25] [Codex] [tracker] 统一 tracker.html 与 executive-roadmap.html 的视觉语言，优化面板、按钮、输入反馈和小屏适配
[2026-05-25] [Codex] [deploy] 部署视觉统一更新到 Netlify 生产环境，确认三页面 HTTP 200
[2026-05-25] [Codex] [tracker] 默认进入在线编辑，新增右上角本地快照入口和大项目投屏播放模式，提升正文可读性
[2026-05-25] [Codex] [deploy] 部署 tracker 默认在线编辑和投屏播放更新到 Netlify 生产环境
[2026-05-25] [Codex] [roadmap] 增加高层路线图按周三周期从 Firebase 同步周报进展的机制，使用 localStorage 缓存避免频繁刷新
[2026-05-25] [Codex] [deploy] 部署 roadmap 周三周期同步机制到 Netlify 生产环境
[2026-05-28] [Codex] [docs] 更新 CLAUDE.md，补充近期 tracker 视觉、投屏播放和 roadmap 周三同步机制，方便 Claude Code 接手协作
```
