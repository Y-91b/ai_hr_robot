# 截图与图示索引

> 截图来自本机真实运行的配置台（`IM_CHANNEL=email`、`MAIL_MODE=mock`、`LLM_MODE=off`）。  
> 数据为虚构演示数据；本地路径已替换为 `/opt/hr-ai-robot/.env`；没有真实候选人、密钥或内网 IP。

## 1. 配置台截图

| 文件 | 页面 | 操作目的 | 关键区域 | 用于 |
|---|---|---|---|---|
| `docs/assets/screenshots/admin-login.png` | `/admin/login` | 首次登录 | 口令输入框、进入按钮、锁定提示 | 快速开始 |
| `admin-index.png` | `/admin` | 系统体检 | 正常 / 待处理 / 不通过、检查清单 | 首页、快速开始、IT 手册 |
| `admin-setup.png` | `/admin/setup` | 安装向导 | 缺项、状态、去配置按钮 | 快速开始、IT 手册 |
| `admin-company.png` | `/admin/company` | 公司资料 | 公司名、HR 信息、招聘邮箱、面试地点、调度 | 产品介绍、快速开始、IT 手册 |
| `admin-org.png` | `/admin/org` | 组织与主管 | 部门列表、主管、联系方式、授权状态、生效群、岗位数 | 快速开始、IT 手册 |
| `admin-org-edit.png` | `/admin/org?dept=技术部` | 编辑部门 | 主管姓名、邮箱、飞书 open_id、钉钉 userId、两套部门群 | 快速开始、IT 手册 |
| `admin-positions.png` | `/admin/positions` | 岗位与筛选 | 关键词、硬性条件、权重、阈值、启停 | 快速开始、IT 手册 |
| `admin-im.png` | `/admin/im` | 办公软件 | 飞书 / 钉钉 / 纯邮件、钉钉 @ 提示 | 产品介绍、快速开始、纯邮件教程 |
| `admin-email.png` | `/admin/email` | 邮箱 | 邮件模式、SMTP/IMAP/Resend、允许域名、HR 邮箱 | 快速开始、纯邮件教程、IT 手册 |
| `admin-models.png` | `/admin/models` | 大模型 | 供应商、Base URL、模型、Key、优先级、探测 | 快速开始、IT 手册 |

## 2. 图示

| 文件 | 内容 | 用于 |
|---|---|---|
| `docs/assets/diagrams/workflow.svg` | 收简历 → 解析筛选 → 部门打包 → 主管反馈 → HR 审批 → 候选人回执 | 首页、产品介绍、业务流程 |
| `docs/assets/diagrams/roles.svg` | HR、主管、候选人、IT 与协调引擎的关系 | 产品介绍 |
| `docs/assets/diagrams/channels.svg` | 飞书、钉钉、纯邮件三种渠道对比 | 产品介绍 |
| `docs/assets/diagrams/approval.svg` | 面试通知审批闸门 | 产品介绍、业务流程 |

## 3. 截图规范

- 一张截图对应一个操作目标，不把十几个步骤塞进一张图；
- 截图下方必须有一句图注，说明「这是什么页面、看哪里」；
- 正文宽度下截图可能缩小，站点支持点击放大（灯箱）；
- 更新截图时使用演示数据，禁止真实简历、真实邮箱、密钥、内网 IP；
- 新增截图后在 `DELIVERY/DOCUMENTATION_SCREENSHOT_INDEX.md` 登记。

## 4. 未包含的截图

- 独立候选人列表 / 详情 / 看板 / CRM：**产品非目标，不提供这些界面**，不是截图缺失；
- 飞书真实群消息：需要企业应用与测试群；
- 钉钉真实群消息：需要企业内部机器人、Stream、测试群；
- Resend 控制台：需要测试域名、API Key、Webhook Secret；
- 候选人真实邮件：涉及个人信息，不放入公开文档。

这些真机链路在 `docs/product/产品边界与安全.md` 与 `DELIVERY/DOCUMENTATION_CONTENT_MATRIX.md` 中标记为 BLOCKED。
