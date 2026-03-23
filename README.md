# OKR 周报追踪工具

## 项目概述
团队重点工作 OKR 周报追踪工具，支持多人协作编辑，每周自动生成新版本。

## 技术栈
- **前端**: 纯 HTML/CSS/JS 单文件（无框架），Apple 风格 UI
- **存储**: Firebase Realtime Database（已配置）
- **部署**: Netlify 静态托管
- **防爬**: `<meta name="robots" content="noindex,nofollow">`

## 文件结构
```
index.html      ← 全部代码（HTML + CSS + JS），直接部署
部署指南.md      ← 给非技术用户的部署说明
README.md       ← 本文件（给开发者/Claude Code）
```

## Firebase 数据结构
```
okr/
  meta/
    weekList: ["2026-03-09", "2026-03-16", ...]   ← 所有周的周一日期
  weeks/
    2026-03-16/
      struct: [                                      ← 目标结构（顺序）
        { id: "o1", title: "...", krIds: ["k1a","k1b",...] },
        ...
      ]
      krs: {                                         ← 所有 KR 数据
        k1a: { id, title, owner, pct, status, thisWeek, lastWeek },
        k1b: { ... },
        ...
      }
```

**注意**: Firebase 会把 JS 数组存成对象 `{0:...,1:...}`，代码中 `fixArr()` 和 `fixWeekData()` 负责读取后修复。

## 当前 Firebase 配置
已配置在 index.html 中，项目: `family-sync-app-b3d51`（复用已有 Firebase 项目，OKR 数据在 `okr/` 路径下，与其他数据隔离）。

## 部署方式
Netlify 手动拖拽部署。把 index.html 所在文件夹拖到 Netlify 即可。

## 已实现的功能
1. ✅ 重点工作（Objective）的增删改、拖拽排序
2. ✅ 关键任务（KR）的增删改、拖拽排序、责任人字段
3. ✅ 每个 KR 有「本周进展」和「上周进展」两栏
4. ✅ 进度百分比 ＋/－ 调节，进度条可视化
5. ✅ 与上周对比：虚线标记上周进度，显示变化量 (+5/-3)
6. ✅ 每周一自动生成新版本（克隆上周数据，上周进展自动填入「上周」栏，本周留空）
7. ✅ ‹ › 切换历史周查看
8. ✅ 每个 KR 可查看全历史（右侧抽屉）
9. ✅ Firebase 实时云端保存，多人协作
10. ✅ 编辑文字时不重建 DOM（saveDot 局部更新保存状态）
11. ✅ 拖拽只在 ≡ 手柄上触发，不影响文字选择
12. ✅ Enter 键完成输入
13. ✅ Apple 风格视觉（SF Pro 字体、CSS 变量色彩体系、圆角、hover 动效）
14. ✅ textarea 自适应高度
15. ✅ 搜索引擎 noindex

## 已知限制
- 多人同时编辑同一个 KR 会最后写入者胜出（不同 KR 无冲突）
- 没有用户身份/登录系统
- 没有权限控制（知道链接就能编辑）
- 单文件架构，代码量大了以后维护性一般

## 设计原则
- 包豪斯极简 → 已演进为 Apple 风格极简
- 不堆砌装饰，逻辑清晰为主
- 所有交互都要有 hover 反馈
- 文字编辑不能被打断（不允许全量 re-render）
- 移动端友好（响应式布局）
