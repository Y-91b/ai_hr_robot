# 文档体系重构报告

> 本轮目标：让公司负责人、HR、部门主管、IT 管理员都能通过文档完成自己的任务，并把 GitHub Pages 升级为产品级中文文档站。
> 本轮只改文档、文档站构建、主题与测试护栏，没有扩大业务代码范围。

## 1. 新文档结构

```text
README.md                         产品优先入口 + 两条部署路径

docs/
├── index.md                      产品门户首页
├── product/
│   ├── 产品介绍.md
│   ├── 核心功能.md
│   ├── 业务流程.md
│   ├── 使用场景.md
│   └── 产品边界与安全.md
├── guide/
│   ├── 快速开始_非技术版.md
│   ├── HR日常使用手册.md
│   ├── 部门主管使用手册.md
│   ├── IT管理员配置手册.md
│   ├── 纯邮件模式教程.md
│   └── 常见问题.md
├── ops/
│   ├── deployment.md
│   ├── PostgreSQL运维.md
│   ├── 备份与恢复.md
│   ├── 故障排查.md
│   ├── Resend邮件链路.md
│   └── 钉钉机器人创建清单.md
└── API.md
```

旧的产品文档（`产品功能清单.md`、`产品文档_v2_*.md` 等）保留为历史资料，不进入站点。

## 2. 文件改动

| 文件 | 改动 |
|---|---|
| `README.md` | 重写为产品优先：角色入口、闭环、三种模式、真实克隆地址、本机/生产两条路径、边界 |
| `docs/index.md` | 新增门户首页：Hero、角色入口、能力卡片、渠道、真实截图、三条路径 |
| `docs/product/产品介绍.md` | 重写；加入流程图、角色图、渠道图、配置台截图、真实边界 |
| `docs/product/核心功能.md` | 新增；收/筛/派/听/审/记，含算子、状态推进、接口 |
| `docs/product/业务流程.md` | 新增；闭环、审批闸门、候选人回执、异常分支 |
| `docs/product/使用场景.md` | 新增；无 IM、飞书、钉钉、试跑四种场景 |
| `docs/product/产品边界与安全.md` | 新增；产品能力矩阵（定位 / 状态 / 证据）、非目标、待完善、BLOCKED、密钥与隐私 |
| `docs/guide/快速开始_非技术版.md` | 重写为 9 步图文教程，加入 8 张截图与关键警告 |
| `docs/guide/HR日常使用手册.md` | 新增；按每日任务组织，明确候选人列表 UI 属于产品非目标 |
| `docs/guide/部门主管使用手册.md` | 新增；一句话回复、绑定、飞书/钉钉/邮件差异 |
| `docs/guide/IT管理员配置手册.md` | 重写；安装流程、字段映射、截图、验收、限制 |
| `docs/guide/纯邮件模式教程.md` | 新增；SMTP/IMAP/Resend 两种方案、10 步闭环 |
| `docs/guide/常见问题.md` | 新增；按现象排查 |
| `docs/ops/deployment.md` | 重写开头与关键段落；真实克隆地址、本机/生产路径、PG、备份、排障链接 |
| `docs/ops/PostgreSQL运维.md` | 新增；合并建库、连接、迁移、常见错误 |
| `docs/ops/备份与恢复.md` | 新增；数据库/配置/文件、恢复顺序、演练 |
| `docs/ops/故障排查.md` | 新增；服务、收信、分发、审批、Resend、配置台、数据库 |
| `docs/README.md` | 更新为文档源索引与发布规则 |
| `AGENT.md` | 更新文档地图 |
| `scripts/build_docs_site.py` | 支持 19 个页面、资源复制、图片/链接改写、分组导航、主题 |
| `docs/site_theme/` | 新增自定义 CSS / JS（设计系统、卡片、Hero、灯箱、深色模式） |
| `docs/assets/screenshots/` | 新增 10 张真实配置台截图 |
| `docs/assets/diagrams/` | 新增 4 张 SVG 流程图 |
| `docs/assets/brand/` | 新增 logo / favicon |
| `tests/test_api_misc.py` | 前端文件检查忽略 `docs/site_theme/` |
| `tests/test_quality.py` | 保留文档站构建测试，校验页面与链接 |

## 3. 文档站技术方案

保持现有 MkDocs Material，不迁移 React：

- `scripts/build_docs_site.py` 生成 `site_src/`；
- 复制 `docs/assets/` 与 `docs/site_theme/`；
- 生成 `mkdocs.yml`：19 页、5 个分组导航、中文、Material；
- `.github/workflows/docs-pages.yml` 构建并发布 GitHub Pages；
- 站内 `.md` 链接由构建脚本改写，MkDocs 再转换为目录 URL；
- 图片与 SVG 由构建脚本改写为正确相对路径；
- 交付报告、质量审计、设计稿不进入 `PAGES`。

## 4. 设计系统

使用 UI/UX Pro Max 2.15.0 生成并落地：

| 项 | 采用 |
|---|---|
| 风格 | Minimalism / Swiss Style，企业文档站 |
| 主色 | Slate `#475569` |
| 强调色 | Link Blue `#2563EB` |
| 背景 | `#F8FAFC` |
| 正文 | `#1E293B` |
| 字体 | Noto Sans SC / PingFang SC / Microsoft YaHei，系统中文字体优先 |
| 布局 | 左侧导航 + 正文 + 右侧目录；首页门户式 Hero + 卡片 |
| 交互 | 卡片 hover、搜索、截图点击放大、深色模式、可见焦点 |
| 响应式 | 1440 / 1024 / 768 / 390 四档验证 |

## 5. 真实截图

本机以 `IM_CHANNEL=email`、`MAIL_MODE=mock`、`LLM_MODE=off` 启动真实配置台，
使用演示数据库与虚构公司/候选人数据，Playwright 截取：

1. 登录页；
2. 系统体检；
3. 安装向导；
4. 公司与邮箱；
5. 组织与主管；
6. 部门编辑抽屉；
7. 岗位与筛选；
8. 办公软件；
9. 邮箱；
10. 大模型。

截图中的本地路径已替换为 `/opt/hr-ai-robot/.env`，没有真实候选人、密钥、内网 IP。

## 6. 验证

```text
python scripts/build_docs_site.py        通过，19 页
mkdocs build --strict                    通过，无链接警告
站内链接/锚点检查                         0 错误（404.html 的站点根路径除外）
Playwright 1440/1024/768/390             无横向溢出、无失败图片、无控制台错误
深色模式 / 截图灯箱                       通过
```

## 7. 仍需后续处理（Phase 3 分类）

### 7.1 产品范围内的真实缺口

- 企业通讯录查询未实现（P2，可用平台后台手工替代）；
- 部门停用 / 归档未实现（P2）。

### 7.2 可选增强

- 安装向导没有强制闸门（P3）；
- 公司 / 组织 / 岗位页没有两步预演（P3；API 已有 `confirm`）；
- 移动端宽表格可读性一般（P3）；
- 文档站没有评论、版本切换和多语言（P3，非产品功能）。

### 7.3 外部凭据阻塞（BLOCKED）

- 飞书 / 钉钉真机链路；
- Resend / SMTP / IMAP 真机链路。

### 7.4 非目标（不是缺陷）

- 独立候选人列表 UI、候选人详情 UI、招聘看板、候选人 CRM；
- 完整 ATS / 完整招聘生命周期；
- 笔试、测评、面试官评价、人才库；
- 候选人自助选时门户。
