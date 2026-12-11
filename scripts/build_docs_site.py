"""把精选 Markdown 组装成 MkDocs 文档站源码。

为什么是「构建时生成」而不是「复制一份提交进仓库」：

- 产品介绍、快速开始、IT 手册是仓库里的原始文档，站点必须跟它们同一份来源；
- 复制一份提交，早晚出现「网页更新了、仓库文档没更新」或反过来；
- 每次构建重新读取、改写站内链接、生成导航，源文档改了站点自动跟着变。

只发布对外可看的页面。交付报告、质量审计、设计稿、内部排障记录不进站点。
新增文档要发布时，在 ``PAGES`` 里加一行；如果已发布文档链到了未收录的
本地 Markdown，构建会直接失败，避免上线一个 404 链接。
"""

from __future__ import annotations

import os
import posixpath
import re
import shutil
import sys
from pathlib import Path, PurePosixPath

import yaml

BASE_DIR = Path(__file__).resolve().parents[1]
OUT_DIR = BASE_DIR / "site_src"
CONTENT_DIR = OUT_DIR / "content"

#: (仓库内源文件, 站点内路径, 导航标题)
PAGES: tuple[tuple[str, str, str], ...] = (
    ("docs/product/产品介绍.md", "product/index.md", "产品介绍"),
    ("docs/guide/快速开始_非技术版.md", "guide/quick-start.md", "快速开始"),
    ("docs/guide/IT管理员配置手册.md", "guide/it-admin.md", "IT 管理员手册"),
    ("docs/ops/deployment.md", "ops/deployment.md", "部署手册"),
    ("docs/ops/Resend邮件链路.md", "ops/resend.md", "Resend 邮件链路"),
    ("docs/ops/钉钉机器人创建清单.md", "ops/dingtalk.md", "钉钉机器人"),
    ("docs/API.md", "api.md", "API 文档"),
)

#: 站点地址不写死：GitHub Actions 里用 GITHUB_REPOSITORY 推断（适用于工作室
#: 任意镜像仓库）；本地构建留空，不生成 canonical 链接。需要固定时用
#: DOCS_SITE_URL 覆盖，例如 https://<org>.github.io/<repo>/。
FALLBACK_REPO_URL = "https://gitee.com/ncepu-bj/hr-ai-robot"


def _site_url() -> str:
    explicit = (os.environ.get("DOCS_SITE_URL") or "").strip()
    if explicit:
        return explicit.rstrip("/") + "/"
    repo = (os.environ.get("GITHUB_REPOSITORY") or "").strip()
    owner, _, name = repo.partition("/")
    if not owner or not name:
        return ""
    if name.lower() == f"{owner.lower()}.github.io":
        return f"https://{owner.lower()}.github.io/"
    return f"https://{owner.lower()}.github.io/{name}/"


def _repo_url() -> str:
    explicit = (os.environ.get("DOCS_REPO_URL") or "").strip()
    if explicit:
        return explicit
    server = (os.environ.get("GITHUB_SERVER_URL") or "https://github.com").rstrip("/")
    repo = (os.environ.get("GITHUB_REPOSITORY") or "").strip()
    return f"{server}/{repo}" if repo else FALLBACK_REPO_URL

_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")
_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")

INDEX_MD = """# AI-HR 招聘协调系统

把「HR 收简历 → AI 筛选 → 按部门派给主管 → 主管给面试名单与时间 →
通知候选人 → 处理确认/改期」自动化。不替代 ATS，候选人只收邮件。

## 先看哪一页

| 你是谁 | 从这里开始 |
|---|---|
| HR / 部门主管 / 第一次接触 | [快速开始](guide/quick-start/)：不写代码，按页面点完 |
| 公司 IT / 要装系统 | [部署手册](ops/deployment/) → [IT 管理员手册](guide/it-admin/) |
| 想了解产品定位与边界 | [产品介绍](product/) |
| 要对接接口或排查邮件 | [API 文档](api/)、[Resend 邮件链路](ops/resend/) |

## 三种运行模式

| 模式 | 适用 |
|---|---|
| 飞书 | 公司日常用飞书，群机器人 + 应用身份 |
| 钉钉 | 公司日常用钉钉，Stream 长连接，群里需 @ 机器人 |
| 纯邮件 | 没有飞书/钉钉，主管、HR、候选人全部靠邮件 |

## 安全边界

- 主管提出面试安排只生成草稿，**HR 确认后**才给候选人发正式通知；
- 配置台密钥只写 `.env`，页面只显示掩码；
- 纯邮件模式建议设置公司域名白名单，并保持「主管绑定需 HR 确认」。
"""


def _page_url(site_path: str) -> str:
    """站点内文件 → MkDocs 目录式 URL 的目录部分。"""
    path = PurePosixPath(site_path)
    if path.name == "index.md":
        return str(path.parent) if str(path.parent) != "." else ""
    return str(path.with_suffix(""))


def _rewrite_links(text: str, source: PurePosixPath, site_path: str) -> str:
    """把源文档里的相对 .md 链接改写成站点 URL。

    MkDocs 默认使用目录式 URL（``guide/quick-start.md`` → ``guide/quick-start/``），
    直接把 ``.md`` 链接原样搬过去会 404。这里按源文件位置解析目标，再换成
    两个站点页面之间的相对地址，锚点原样保留。
    """
    source_to_site = {PurePosixPath(src): dst for src, dst, _ in PAGES}
    current_dir = _page_url(site_path)
    out_lines: list[str] = []
    in_fence = False

    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if in_fence:
            out_lines.append(line)
            continue

        def replace(match: re.Match[str]) -> str:
            label, target = match.group(1), match.group(2).strip()
            if not target or target.startswith("#") or _SCHEME_RE.match(target):
                return match.group(0)
            path_part, _, anchor = target.partition("#")
            if not path_part.endswith(".md"):
                return match.group(0)
            resolved = PurePosixPath(
                posixpath.normpath(posixpath.join(str(source.parent), path_part))
            )
            destination = source_to_site.get(resolved)
            if destination is None:
                raise SystemExit(
                    f"文档站构建失败：{source} 链接到未收录的文档 {path_part}。"
                    "请在 scripts/build_docs_site.py 的 PAGES 里登记后再发布。"
                )
            relative = posixpath.relpath(_page_url(destination) or ".", start=current_dir or ".")
            url = "./" if relative == "." else f"{relative}/"
            return f"[{label}]({url}{'#' + anchor if anchor else ''})"

        out_lines.append(_LINK_RE.sub(replace, line))

    return "\n".join(out_lines) + "\n"


def _build_config() -> dict:
    site_url = _site_url()
    repo_url = _repo_url()
    config: dict = {
        "site_name": "AI-HR 招聘协调系统",
        "site_description": "招聘协调自动化：收简历、筛选、分发、面试通知与候选人回执",
        "repo_name": "GitHub",
        "docs_dir": "content",
        "site_dir": "site",
        "use_directory_urls": True,
        "theme": {
            "name": "material",
            "language": "zh",
            "features": [
                "navigation.sections",
                "navigation.top",
                "search.suggest",
                "search.highlight",
                "content.code.copy",
            ],
            "palette": [
                {
                    "scheme": "default",
                    "primary": "indigo",
                    "toggle": {"icon": "material/brightness-7", "name": "切换到深色模式"},
                },
                {
                    "scheme": "slate",
                    "primary": "indigo",
                    "toggle": {"icon": "material/brightness-4", "name": "切换到浅色模式"},
                },
            ],
        },
        "nav": [{"首页": "index.md"}]
        + [({title: site_path}) for _, site_path, title in PAGES],
        "markdown_extensions": [
            "admonition",
            "attr_list",
            "tables",
            "toc",
            "pymdownx.superfences",
            "pymdownx.tabbed",
        ],
    }
    if site_url:
        config["site_url"] = site_url
    if repo_url:
        config["repo_url"] = repo_url
    return config


def build(out_dir: Path = OUT_DIR) -> Path:
    content_dir = out_dir / "content"
    if out_dir.exists():
        for child in out_dir.iterdir():
            if child.name == ".gitignore":
                continue
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()
    content_dir.mkdir(parents=True, exist_ok=True)

    for source_path, site_path, _title in PAGES:
        source = BASE_DIR / source_path
        if not source.exists():
            raise SystemExit(f"文档站构建失败：找不到源文件 {source_path}")
        text = source.read_text(encoding="utf-8")
        rewritten = _rewrite_links(text, PurePosixPath(source_path), site_path)
        target = content_dir / site_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(rewritten, encoding="utf-8")

    (content_dir / "index.md").write_text(INDEX_MD, encoding="utf-8")
    (out_dir / "mkdocs.yml").write_text(
        yaml.safe_dump(_build_config(), allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    return out_dir


if __name__ == "__main__":
    target_dir = build()
    print(f"文档站源码已生成：{target_dir}")
    print(f"本地预览：cd {target_dir} && mkdocs serve")
    sys.exit(0)
