# 文档站视觉与构建验收

> 验收对象：本地构建的 MkDocs 站点（不是线上 GitHub Pages）。  
> 本轮未推送到远端，因此不声称线上页面已更新；线上部署由 `docs-pages` 工作流负责。

## 1. 设计系统

使用 UI/UX Pro Max 2.15.0：

- 安装位置：`/home/user/.trae/skills/ui-ux-pro-max`，并同步到 `/home/user/.trae-cn/skills/ui-ux-pro-max`；
- 设计方向：FAQ / Documentation Landing + Minimalism / Swiss Style；
- 主色：`#475569`；强调色：`#2563EB`；背景：`#F8FAFC`；正文：`#1E293B`；
- 字体：Noto Sans SC / PingFang SC / Microsoft YaHei，系统中文字体优先；
- 组件：Hero、角色卡、能力卡、渠道卡、提示块、步骤条、截图、流程图、灯箱、深色模式。

## 2. 构建结果

```bash
python scripts/build_docs_site.py
# 文档站源码已生成：site_src

cd site_src
mkdocs build --strict
# INFO - Documentation built in 0.44 seconds
```

- 页面数：19；
- 导航分组：首页、产品、使用教程、管理员、部署与运维、开发与接口；
- 截图：10 张；SVG 图示：4 张；
- 无链接警告，无缺失资源。

## 3. 链接与资源检查

使用自建 HTML 解析脚本检查：

- 遍历所有构建后的 HTML；
- 检查站内 `href` / `src` 文件是否存在；
- 检查页内锚点是否存在；
- `404.html` 使用站点根路径（`/assets/...`），属于 GitHub Pages 子路径部署的正常写法，单列为排除项。

结果：

```text
errors 0
exit=0
```

另外用 Playwright 检查：

- `badImgs`：所有页面为空（没有加载失败的图片）；
- `requestfailed`：无失败请求；
- `console`：无 console error。

## 4. 响应式验收

视口：1440×1000、1024×900、768×900、390×844。  
页面：首页、产品介绍、业务流程、快速开始、IT 手册、常见问题。

| 宽度 | 横向溢出 | 失败图片 | 控制台错误 |
|---|---|---|---|
| 1440 | 无 | 无 | 无 |
| 1024 | 无 | 无 | 无 |
| 768 | 无 | 无 | 无 |
| 390 | 无 | 无 | 无 |

移动端观察：

- 首页 Hero 改为单列，按钮换行正常；
- 侧栏折叠为抽屉，目录可展开；
- 表格不溢出，但列多时文字换行较密；
- 截图按容器宽度缩放，点击可打开灯箱看原图。

## 5. 深色模式与灯箱

- 点击主题切换后 `body[data-md-color-scheme=slate]`，背景 `rgb(11, 18, 32)`；
- 深色模式下正文、卡片、按钮、提示块对比度正常；
- 点击截图生成 `.hr-lightbox`，显示原图；点击遮罩关闭；
- 灯箱元素计数：1（打开时）。

## 6. 验收证据

| 文件 | 内容 |
|---|---|
| `DELIVERY/qa/final-home-1440.png` | 首页桌面首屏 |
| `DELIVERY/qa/final-home-390.png` | 首页移动端首屏 |
| `DELIVERY/qa/final-quick-1440.png` | 快速开始桌面首屏 |
| `DELIVERY/qa/final-home-dark3.png` | 首页深色模式 |

## 7. 已知问题

1. 1440 桌面下正文宽度约 952px，配置台截图显示为约 66% 缩放；已提供点击放大，后续可考虑单独裁切关键区域。
2. 移动端宽表格文字换行较密，未出现横向溢出；可后续改为横向滚动或卡片化。
3. 深色模式需要用户点击切换，未强制跟随系统；这是 Material 的默认行为。
4. 线上 GitHub Pages 未在本轮验证：本轮不推送，部署由工作流完成。
5. 飞书 / 钉钉 / Resend 真机截图缺失：需要外部凭据，已标记 BLOCKED。
