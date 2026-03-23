# CLAUDE.md

## 项目上下文
这是一个团队 OKR 周报追踪工具。纯前端单文件（index.html），用 Firebase Realtime Database 做云端存储，Netlify 部署。

## 代码架构
- **单文件 HTML**：所有 CSS 在 `<style>` 里，所有 JS 在 `<script>` 里
- **无框架**：原生 JS，innerHTML 渲染，手动状态管理
- **状态对象**: 全局变量 `S`，包含 meta/wi/wd/prev/loading/ss/drawer
- **渲染机制**: `render()` 全量重建 DOM。文字编辑时不调 render，只调 `saveDot()` 更新保存指示器

## 关键约束
1. **编辑时绝不能调 render()** — 会销毁正在输入的 input/textarea，打断用户
2. **Firebase 数组问题** — Firebase 把 `[]` 存成 `{0:...,1:...}`，读取后必须用 `fixArr()` 修复
3. **拖拽只在 ≡ 手柄上** — 不要给整个行加 `draggable`，会和文字选择冲突
4. **Enter 键 blur** — 单行 input 按 Enter 退出编辑（函数 `ek()`）
5. **Firebase 配置已内嵌** — 不要改动 firebaseConfig 对象里的值

## 开发方式
- 直接编辑 `index.html`
- 本地用浏览器打开即可测试（需要网络连接 Firebase）
- 部署：把文件夹拖到 Netlify

## 视觉风格
- Apple 风格极简：SF Pro 字体、CSS 变量色系、圆角、hover 过渡
- CSS 变量定义在 `:root` 里（--bg, --fg, --gray1~5, --blue, --red, --green, --orange）
- 不要加重装饰，保持干净
