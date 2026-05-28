# 团队 OKR 工作台

这是一个整合版 OKR 项目，包含两个页面：

- `index.html`：项目入口页
- `tracker.html`：原 Claude Code 周报追踪工具，使用 Firebase Realtime Database 保存多人协作数据
- `executive-roadmap.html`：高层汇报用年度路线图，基于当前 OKR 数据整理为项目/子项目演进视图

## 当前数据

当前快照来自：

- `/Users/dongzhongli/Downloads/团队OKR-2026-05-22.xlsx`

已保存到：

- `data/current-okr.json`：结构化数据快照
- `data/团队OKR-2026-05-22.xlsx`：原始 Excel 备份

覆盖周次：

- W11-W21
- 最新周：2026-05-18
- 月份：2026-03 到 2026-05

## 部署方式

这是纯静态项目，可以部署到任意静态服务器。

最简单方式：

1. 上传整个 `okr-integrated-project` 文件夹
2. 服务器入口指向 `index.html`
3. 访问入口页后选择“周报编辑”或“年度项目路线图”

如果部署到 Netlify、Vercel、Nginx、Apache 或对象存储静态网站，直接把整个目录作为静态站点根目录即可。

## 注意事项

- `tracker.html` 保留原 Firebase 配置，访问时需要网络连接 Firebase。
- 当前本地环境可能无法加载 Firebase SDK，因此 `tracker.html` 先显示连接说明页；点击“连接 Firebase 进入在线编辑”后才尝试进入原在线编辑模式。
- `executive-roadmap.html` 是静态汇报页，不依赖 Firebase。
- 如果未来更新 Excel，需要重新生成 `data/current-okr.json`，并同步更新 `executive-roadmap.html` 的汇报内容。
- 当前项目没有登录和权限控制。如果部署到公网，请在服务器层面增加访问控制。

## 给 Claude Code 继续接手

请先阅读：

- `CLAUDE.md`：完整接手说明、历史背景、代码约束
- `NEXT_STEPS.md`：建议下一步任务清单

重点注意：

- 周报工具编辑时不要随意触发全量 `render()`。
- Firebase 数组读取后要通过 `fixArr()` 修复。
- 高层路线图要保持高层汇报口径，不要变成周报流水账。
