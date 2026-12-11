# 产品能力与实现状态矩阵

> 产品定位：面向企业的 **AI 简历筛选与面试邀约自动化系统**。
> Web 配置台用于部署阶段的企业级初始化与个性化配置，不是完整 ATS，也不是候选人管理平台。
> **产品定位与实现状态是两列，不能混为一谈。**

| 能力 | 产品定位 | 实现状态 | 代码 / 证据 | 优先级 / 备注 |
|---|---|---|---|---|
| 简历接收：IMAP 邮箱 | 核心业务 | 已实现（真机 BLOCKED） | `service/inbound_email.py`、`client/mailbox.py` | 真机需测试邮箱 |
| 简历接收：Resend 入站 | 核心业务 | 已实现（mock 合约，真机 BLOCKED） | `api/v1/resend.py`、`service/resend_inbound.py` | 真机需域名/密钥 |
| 简历接收：飞书 / 钉钉群文件 | 核心业务 | 已实现（真机 BLOCKED） | `api/v1/feishu.py`、`service/dingtalk_stream.py` | 需平台权限与测试群 |
| 简历接收：本地导入脚本 | 核心业务 | 已实现 | `scripts/ingest_sample.py` 等 | — |
| 简历解析：PDF / DOCX / TXT | 核心业务 | 已实现 | `client/resume_parser.py` | OCR 为可选依赖 |
| AI 筛选：硬性条件 / 加权 / 阈值 | 核心业务 | 已实现 | `service/screening.py` | — |
| AI 筛选：大模型抽取与语义分 | 核心业务 | 已实现（无 Key 时降级） | `service/extraction.py`、`client/llm.py` | 外部模型可选 |
| 筛选结果输出与按部门分发 | 核心业务 | 已实现 | `service/notification.py`、`service/orchestrator.py` | — |
| 主管自然语言反馈 | 核心业务 | 已实现 | `service/feedback.py`、`service/extraction.py` | — |
| HR 审批闸门 | 核心业务 | 已实现 | `service/notification.py:653`、`service/feedback.py:188` | 默认开启 |
| 面试邀约发送 | 核心业务 | 已实现 | `service/notification.py` | 真机渠道 BLOCKED |
| 候选人确认 / 改期 / 放弃 | 核心业务 | 已实现 | `service/inbound_email.py:374`、`service/extraction.py:37-111` | — |
| 企业基本信息配置 | 部署配置 | 已实现 | `/admin/company` | — |
| 组织架构与部门配置 | 部署配置 | 部分实现 | `/admin/org` | 无停用 / 归档，P2 |
| 岗位及招聘规则配置 | 部署配置 | 已实现 | `/admin/positions` | — |
| 部门主管与人员配置 | 部署配置 | 部分实现 | `/admin/org`、`service/feedback.py` 绑定 | 通讯录查询未实现，P2 |
| LLM 供应商 / 模型 / API 参数 | 部署配置 | 已实现 | `/admin/models`、`service/llm_probe.py` | — |
| 飞书 / 钉钉 / 纯邮件渠道配置 | 部署配置 | 已实现（mock 合约） | `/admin/im`、`config/settings.py` | 真机 BLOCKED |
| 邮件系统与通信参数 | 部署配置 | 已实现（mock 合约） | `/admin/email`、`client/resend.py` | 真机 BLOCKED |
| 招聘流程参数（调度/确认时限/保留期） | 部署配置 | 已实现 | `config/settings.py`、`/admin/system` | — |
| 系统运行与安全设置 | 部署配置 / 运维 | 已实现 | `.env`、`/admin/system`、`web/auth.py` | — |
| 系统健康检查与安装向导 | 运维能力 | 已实现 | `/health`、`/admin`、`/admin/setup` | 向导无强制闸门，P3 |
| 配置审计 | 运维能力 | 已实现 | `service/config_service.py`、`model/config_audit.py` | 不记录密钥 |
| 配置撤销 | 运维能力 | 部分实现 | `service/config_service.py:371` | 仅模型 / 系统 |
| 候选人只读 API（查询/明细/导出/删除/恢复） | 支撑能力（API） | 已实现 | `api/v1/recruitment.py` | 不是候选人管理 UI |
| 独立候选人列表 UI | **非目标** | 不提供 | — | 不是开发缺陷 |
| 候选人详情 UI / 招聘看板 / 候选人 CRM | **非目标** | 不提供 | — | 不是开发缺陷 |
| 完整 ATS / 完整招聘生命周期 | **非目标** | 不提供 | — | 不是开发缺陷 |
| 笔试 / 测评 / 面试官评价 / 人才库 | **非目标** | 不提供 | — | 不是开发缺陷 |
| 候选人自助选时门户 | **非目标** | 不提供 | — | 候选人只收邮件 |
| 企业通讯录查询 | 部署配置（辅助） | 未实现 | 无查询接口 | 真实缺口，P2 |
| 部门停用 / 归档 | 部署配置 | 未实现 | 只有新增/编辑 | 真实缺口，P2 |
| 安装向导强制闸门 | 部署配置（体验） | 未实现 | 只提示缺项 | 可选增强，P3 |
| 公司/组织/岗位页面两步预演 | 部署配置（体验） | 未实现 | 页面直接保存；API 支持 `confirm` | 可选增强，P3 |
| 移动端宽表格可读性 | 文档站体验 | 待完善 | 现有表格不溢出但较密 | 可选增强，P3 |
| 文档站多语言 / 版本切换 | 文档站增强 | 未实现 | 当前中文单版本 | 可选增强，P3 |

## 状态说明

- **核心业务**：产品必须解决的两条闭环；缺任何一条都不算完成；
- **部署配置**：不同企业上线时的初始化与个性化配置，不等于 ATS 管理功能；
- **运维能力**：健康检查、审计、备份等支撑能力；
- **非目标**：明确不做，不按开发缺陷处理；
- **BLOCKED**：代码/合约已具备，但缺外部凭据，不能声称真机通过。

## 现有未完成事项分类

| 项 | 分类 | 优先级 |
|---|---|---|
| 企业通讯录查询 | 产品范围内真实缺口 | P2 |
| 部门停用 / 归档 | 产品范围内真实缺口 | P2 |
| 安装向导强制闸门 | 可选增强，不影响核心闭环 | P3 |
| 公司 / 组织 / 岗位页面两步预演 | 可选增强；API 已支持 | P3 |
| 飞书 / 钉钉真机验证 | 外部凭据阻塞 | P1 验证 |
| Resend / SMTP / IMAP 真机验证 | 外部凭据阻塞 | P1 验证 |
| 移动端宽表格 | 文档站可选增强 | P3 |
| 文档站多语言 / 版本切换 | 文档站可选增强 | P3 |
