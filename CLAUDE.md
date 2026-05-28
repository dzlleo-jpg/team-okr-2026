# CLAUDE.md

本文件供 Claude Code 快速定位项目上下文。完整的协作规范、技术约束和部署流程请阅读 `AGENTS.md`。

## 快速入口

- **协作手册（所有 Agent 共用）：** `AGENTS.md`
- **线上地址：** https://team-okr-2026.netlify.app
- **本地路径：** `/Users/dongzhongli/团队协作/okr-integrated-project`

## 部署命令

```bash
npx netlify-cli deploy --prod --dir=. --site=5ee0eee4-89d9-401b-abfe-4ab0998e365b
```

部署前必须跑 JS 语法检查，详见 `AGENTS.md` 第 4 节。

## 关键约束速查

1. tracker.html 编辑时不要调 `render()`
2. Firebase 数组用 `fixArr()` 修复
3. 拖拽只在 `≡` 手柄
4. 不要改 `firebaseConfig`
5. ROADMAP_DATA 字符串中不要用 ASCII `"`，用 `「」`
6. 不要引入构建工具或框架
7. 数据更新走 `scripts/extract_okr.py`，不要手动改 JSON

## 当前状态

- tracker.html：默认进入在线编辑；右上角可切本地快照；支持投屏播放模式（一页一个大项目，适合开会投屏）
- executive-roadmap.html：8 个项目 26 个子项目，基础叙事由 `ROADMAP_DATA` 渲染；同时会按周三周期轻量同步 Firebase 最新周报进展
- 部署：Netlify 生产环境已更新（2026-05-25）

## Codex 最近做过的优化

### 1. tracker.html 视觉统一

- 将 tracker 的视觉语言向 `executive-roadmap.html` 对齐：暖灰背景、面板、边线、阴影、按钮反馈、进度条样式统一。
- 提升可读性：重点工作标题、关键任务、进展正文、责任人、状态、进度数字整体放大，行距加宽。
- 优化小屏布局：任务行在窄屏下改为单列，进度和状态不再挤压正文。
- 保留原有编辑红线：文本输入仍然只更新数据和保存状态，不在输入中触发全量 `render()`。

### 2. tracker.html 入口和演示模式

- 页面打开后默认连接 Firebase 在线编辑，不再要求用户先选择查看方式。
- 在线编辑右上角新增 `本地快照`，需要离线/只读查看时再手动切换。
- 在线编辑右上角新增 `投屏播放`：
  - 一页展示一个大项目及其关键任务。
  - 支持上一页、下一页、退出播放。
  - 支持键盘左右键 / PageUp / PageDown 翻页，Esc 退出。
  - 会尝试进入浏览器全屏，但全屏失败不会影响播放。

### 3. executive-roadmap.html 周报同步机制

- 之前 roadmap 完全静态，不会随 tracker 周报更新。
- 现在 roadmap 打开时会按“每周三周期”检查 Firebase 最新周报：
  - 新周三周期首次打开时读取一次 Firebase。
  - 同一周三周期内使用 `localStorage` 缓存，不轮询、不按分钟刷新。
  - 同步范围只包含可靠字段：项目进度、子项目状态百分比、最新周报摘要、最新周标签。
- 不自动改写 `ROADMAP_DATA` 的战略叙事，避免把高层页变成流水账周报。
- 如果 Firebase SDK 加载失败或网络不可用，roadmap 会继续展示静态内容，并显示同步失败提示。

### 4. 协作注意事项

- `executive-roadmap.html` 现在也使用 Firebase 前端 SDK，但只做只读同步；不要新增写入 Firebase 的逻辑。
- 周三周期计算函数是 `syncCycleKey()`，缓存 key 是 `teamOkrRoadmapLiveSync:v2`。
- 如果未来要改变同步节奏，应改周期函数，不要改成 `setInterval` 或频繁刷新。
- 如果要调整高层口径，仍优先改 `ROADMAP_DATA`；同步层只补最新进展信号。

## 不要做的事

- 不要重构成 React/Vue
- 不要 force push
- 不要删除 Firebase 历史数据
- 不要部署半成品
- 不要绕过 extract_okr.py 手动改数据文件
