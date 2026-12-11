# 产品承诺与代码核对矩阵

> 只记录能定位到代码与测试的承诺。
> 状态：PASS = 已实现且有测试；PARTIAL = 部分实现或仅 API；NOT_IMPLEMENTED = 产品范围内未实现；NON_GOAL = 产品非目标；BLOCKED = 需要外部凭据/授权。
> 产品定位与实现状态的完整矩阵见 [`PRODUCT_CAPABILITY_MATRIX.md`](PRODUCT_CAPABILITY_MATRIX.md)。

| 功能描述 | 代码位置 | 页面入口 | 自动化测试 | 状态 | 文档位置 |
|---|---|---|---|---|---|
| 纯邮件模式不调用 IM | `service/notification.py:217`、`config/settings.py` `im_enabled` | `/admin/im` | `tests/test_email_only.py` | PASS | 产品介绍 / 纯邮件教程 |
| 纯邮件 HR 告警走邮箱 | `service/notification.py` `alert_hr` | 无 | `tests/test_email_only.py::test_alert_hr_falls_back_to_email` | PASS | 纯邮件教程 |
| HR 确认后才发候选人 | `service/notification.py:653`、`service/feedback.py:188` | `/admin/email` 等 | `tests/test_interview_confirm_gate.py` | PASS | 产品介绍 / 业务流程 |
| 候选人确认 / 改期 / 放弃识别 | `service/extraction.py:37-111`、`service/inbound_email.py:374` | 无（邮件） | `tests/test_inbound_email.py`、`tests/test_email_threading.py` | PASS | 核心功能 / 主管手册 |
| 邮件指令域名白名单 | `service/feedback.py:279`、`config/settings.py:440` | `/admin/email` | `tests/test_email_only.py`、`tests/test_binding_email.py` | PASS | 边界与安全 / 纯邮件教程 |
| 主管首次绑定需 HR 确认 | `service/feedback.py:188`、`feedback.py:2464` | `/admin/org` | `tests/test_supervisor_binding.py`、`tests/test_binding_email.py` | PASS | 主管手册 / 快速开始 |
| Resend Webhook 验签与入队 | `api/v1/resend.py:21,37`、`client/resend.py:36` | 无（Webhook） | `tests/test_resend.py` | PASS（mock 合约） | Resend 链路 |
| Resend 重试与 dead 状态 | `service/resend_inbound.py` | 无 | `tests/test_resend.py` | PASS | Resend 链路 |
| 候选人软删除 / 恢复 / 导出 / 保留期抹除 | `service/privacy.py:197`、`api/v1/recruitment.py:135,164,207` | 无 UI（API） | `tests/test_privacy.py` | PASS（API） | 边界与安全 |
| 外部模型调用前 PII 脱敏 | `client/llm.py:154` | `/admin/models` | `tests/test_pii_redaction.py` | PASS | 边界与安全 |
| 密钥只写 `.env`、页面只显示掩码 | `service/config_validate.py`、`service/config_admin.py` | `/admin/models`、`/admin/email` | `tests/test_config_admin.py`、`tests/test_admin_models.py` | PASS | 边界与安全 |
| 配置审计不记密钥 | `service/config_service.py` `write_audit` | 配置页底部 | `tests/test_config_service.py` | PASS | IT 手册 |
| 模型 / 系统 / 连接页两步保存 | `web/routes.py:1105`、`service/config_service.py:180` | `/admin/models`、`/admin/system`、`/admin/im`、`/admin/email` | `tests/test_config_service.py`、`tests/test_admin_pages.py` | PASS | IT 手册 |
| 公司 / 组织 / 岗位 API 两步确认 | `api/v1/admin.py:407,467,526` | `/admin/api/*` | `tests/test_config_service.py` | PASS（API） | API 文档 |
| 公司 / 组织 / 岗位页面两步预演 | 无（页面直接保存） | `/admin/company`、`/admin/org`、`/admin/positions` | 无 | NOT_IMPLEMENTED | 边界与安全 |
| 一键撤销上次保存 | `service/config_service.py:371` | 模型 / 系统页 | `tests/test_config_service.py` | PARTIAL（仅 models/system） | IT 手册 |
| 部门新增 / 编辑 / 解绑 / 删草稿 | `web/routes.py:331,457,740,787`、`service/org_admin.py` | `/admin/org` | `tests/test_admin_pages.py` | PASS | IT 手册 |
| 部门停用 / 归档 | 无 | 无 | 无 | NOT_IMPLEMENTED | 边界与安全 |
| 安装向导缺项提示 | `web/routes.py:526`、`service/config_doctor.py` | `/admin/setup` | `tests/test_admin_pages.py` | PASS | 快速开始 / IT 手册 |
| 安装向导强制拦截 | 无 | 无 | 无 | NOT_IMPLEMENTED | 边界与安全 |
| 企业通讯录查询 | 无 | 无 | 无 | NOT_IMPLEMENTED | 边界与安全 / IT 手册 |
| 独立候选人列表 / 详情 / 看板 / CRM | 无 web 路由 | 无 | 无 | NON_GOAL（产品非目标，不是缺陷） | HR 手册 / 常见问题 / 边界与安全 |
| 候选人只读 API | `api/v1/recruitment.py:83,102,386` | `/api/v1/*` | `tests/test_api_misc.py` 等 | PASS（API） | API 文档 |
| 飞书群文件 / 压缩包 | `api/v1/feishu.py:120`、`service/feedback.py:1001` | `/admin/im` | 合约测试 | PARTIAL（需应用权限） | 产品介绍 / IT 手册 |
| 钉钉群文件 / @ 机器人 | `service/dingtalk_stream.py:294`、`client/dingtalk.py` | `/admin/im` | `tests/test_dingtalk.py` | PASS（mock）/ 真机 BLOCKED | 产品介绍 / 主管手册 |
| 飞书 / 钉钉 / SMTP / IMAP / Resend 真机 | 外部平台 | — | 无 | BLOCKED（缺测试凭据） | 边界与安全 |
| 真实配置台截图 | 本地演示环境 | `/admin/*` | Playwright 截图 | PASS | 快速开始 / 产品介绍 |
| 文档站构建与站内链接 | `scripts/build_docs_site.py` | GitHub Pages | `tests/test_quality.py`、链接检查脚本 | PASS | README / 文档索引 |

## 说明

- 「页面入口」为「无」表示该能力通过邮件 / Webhook / API 使用，不在配置台提供按钮；
- 「PARTIAL」不是失败，而是当前版本只完成了一部分，例如只支持 API 或只支持部分分区；
- 所有 BLOCKED 项都需要外部平台凭据或管理员授权，不能用 mock 结果冒充真机成功；
- 发现文档与代码不一致时，以代码和测试为准，并按 `docs/guide/常见问题.md` 记录。
