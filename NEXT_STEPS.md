# NEXT_STEPS.md

## 已完成

- [x] tracker.html 离线只读周报（fetch + script fallback）
- [x] executive-roadmap.html 数据化（ROADMAP_DATA 对象驱动渲染）
- [x] Excel 转 JSON 脚本（scripts/extract_okr.py）
- [x] 统一页面导航（顶部返回链接）
- [x] 旧项目清理（所有散落目录已移入废纸篓）
- [x] Netlify 部署上线
- [x] 多 Agent 协作手册（AGENTS.md）

## 下一步可做

### P2：roadmap 自动生成

从 `data/current-okr.json` 自动生成 `ROADMAP_DATA`，减少手动整理。

思路：
- 按 projectId 分组，按月聚合进展
- 用 AI 或规则压缩每月关键结果为一句话
- 输出可直接粘贴到 executive-roadmap.html 的 JS 对象

### P2：部署访问控制

当前站点公开可访问。如需限制：
- Netlify 付费方案支持密码保护
- 或在 `_headers` 文件中配置 Basic Auth
- 或用 Netlify Identity + Redirect Rules

### P3：tracker 本地编辑 + 导出

当前离线模式是只读。可扩展为：
- 允许本地编辑进度和状态
- 提供"导出 JSON"按钮
- 不写回 Firebase，只下载文件

### P3：视觉风格统一

tracker 是 Apple 极简风，roadmap 是高层汇报风。
可以统一色彩变量和字体，但不强求完全一致。

## 不要做的事

详见 `AGENTS.md` 第 3 节「技术约束」。
