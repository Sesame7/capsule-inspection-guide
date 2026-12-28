# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Sesame Lu
"""Build the complete bilingual handbook or the independent production quick guide."""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from hashlib import sha256
from html import escape, unescape
from pathlib import Path
from typing import cast
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
EDITION_DATE = datetime(2026, 12, 28, tzinfo=UTC)
VERSION = f"{EDITION_DATE:%Y.%m} · v0.10"
PROJECT = "https://github.com/Sesame7/capsule-inspection-guide"
CREDIT = (
    f'<p class="credit">© 2026 <a href="{PROJECT}">Sesame Lu</a> · '
    '原创文字 / <span lang="en">Original text</span> '
    '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> · '
    f'<a href="{PROJECT}/blob/main/NOTICE.md">图像与数据除外 / '
    '<span lang="en">Images and data excluded</span></a></p>'
)


@dataclass(frozen=True)
class Part:
    key: str
    source: str
    zh: str
    en: str
    tasks: str
    english_tasks: str


PARTS = (
    Part(
        "01",
        "chapters/01-overview.html",
        "软件概述",
        "Overview",
        "工作区、账户、权限和语言",
        "Navigation, accounts, access and language",
    ),
    Part(
        "02",
        "chapters/02-inspect.html",
        "生产检测",
        "Inspect",
        "四次曝光、启停、批号和计数",
        "Exposures, start and stop, batch IDs and counts",
    ),
    Part(
        "03",
        "chapters/03-recipe-part1.html",
        "产品配方与视觉算法",
        "Recipe and vision algorithms",
        "模型、标注、面积、尺寸、颜色与验证",
        "Models, annotation, area, size, color and validation",
    ),
    Part(
        "04",
        "chapters/04-connections.html",
        "设备连接与通信",
        "Connections and communication",
        "结果上报、状态、报警和工艺参数",
        "Reporting, status, alarms and process parameters",
    ),
    Part(
        "05",
        "chapters/05-records.html",
        "生产记录与质量分析",
        "Records and quality analysis",
        "批次复核、图像回看、报告与误漏检",
        "Batch review, images, reports and inspection errors",
    ),
    Part(
        "06",
        "chapters/06-cameras.html",
        "相机与视觉系统",
        "Cameras and vision system",
        "相机映射、通道区域与成像质量",
        "Camera mapping, channel ROIs and image quality",
    ),
    Part(
        "A",
        "appendices/A-quick-production.html",
        "日常生产快速指南",
        "Quick production guide",
        "开班前核对、运行监控和交接",
        "Pre-start checks, monitoring and handover",
    ),
    Part(
        "B",
        "appendices/B-new-recipe.html",
        "新产品配方建立与验证",
        "New recipe setup and validation",
        "换型、设置规则和验证样品",
        "Changeovers, inspection rules and sample trials",
    ),
    Part(
        "C",
        "appendices/C-model-update.html",
        "模型更新与标注准则检查",
        "Model update and annotation checklist",
        "准备样本、复核标注、验证与部署",
        "Sampling, label review, validation and deployment",
    ),
    Part(
        "D",
        "appendices/D-camera-maintenance.html",
        "相机维护与恢复检查",
        "Camera maintenance and recovery",
        "检查成像、相机更换和恢复生产",
        "Checking images, replacing cameras and resuming work",
    ),
    Part(
        "E",
        "appendices/E-troubleshooting.html",
        "常见现象与问题排查",
        "Troubleshooting by symptom",
        "按现象查找检查项与处置建议",
        "Find checks and actions for a specific symptom",
    ),
    Part(
        "F",
        "appendices/F-parameters-glossary.html",
        "参数与中英文术语",
        "Parameters and bilingual glossary",
        "单位、计数口径和评价指标",
        "Units, counting rules and evaluation metrics",
    ),
)


@dataclass(frozen=True)
class Entry:
    chapter: str
    anchor: str
    zh: str
    en: str
    section: str
    page: int


def read(name: str) -> str:
    return (ROOT / name).read_text(encoding="utf-8-sig")


def field(pattern: str, source: str) -> str:
    found = re.search(pattern, source, re.DOTALL)
    if not found:
        raise ValueError(f"Missing {pattern!r} in {source[:110]}")
    return found[1]


def case_bytes(source: Path, key: str) -> bytes:
    if source.is_file():
        with ZipFile(source) as package:
            location = (
                "assets/cases/"
                if "assets/cases/case-values.json" in package.namelist()
                else "private/"
            )
            return package.read(location + key)
    return (source / key).read_bytes()


def case_values(source: Path) -> dict[str, str]:
    data = cast(dict[str, object], json.loads(case_bytes(source, "case-values.json")))
    if set(data) != {"hair", "dent"} or not all(
        isinstance(v, str) and v for v in data.values()
    ):
        raise ValueError("Expected two case measurement labels")
    return cast(dict[str, str], data)


def asset_bytes(name: str, cases: Path, checks: dict[str, str]) -> bytes:
    if not re.fullmatch(r"(?:demo|cases)/[\w-]+\.(?:png|svg)", name):
        raise ValueError(f"Unexpected asset path: {name}")
    if name.startswith("demo/"):
        data = (ROOT / "assets" / name).read_bytes()
    else:
        data = case_bytes(cases, name.removeprefix("cases/"))
    if sha256(data).hexdigest() != checks[name]:
        raise ValueError(f"Image differs from the reviewed file: {name}")
    return data


def image_url(name: str, cases: Path, checks: dict[str, str]) -> str:
    data = asset_bytes(name, cases, checks)
    fmt = "image/png" if name.endswith(".png") else "image/svg+xml"
    return f"data:{fmt};base64," + base64.b64encode(data).decode("ascii")


def namespace(css: str, prefix: str) -> str:
    """Isolate the flat, per-file chapter styles in a single paged document."""
    css = re.sub(r"@page\s*\{\s*@bottom-left\s*\{[^{}]*\}\s*\}", "", css)
    rules = re.findall(r"([^{}]+)\{([^{}]*)\}", css)
    if "@" in css or len(rules) != css.count("{"):
        raise ValueError("Move nested rules to styles/book.css")
    scoped: list[str] = []
    for selectors, body in rules:
        head = ", ".join(
            f":where(.{prefix}) {item.strip()}" for item in selectors.split(",")
        )
        scoped.append(head + "{" + body + "}")
    return "\n".join(scoped)


def sections(part: Part, sheets: list[str]) -> list[tuple[str, str]]:
    def load(name: str, scope: str) -> list[tuple[str, str]]:
        source = read(name)
        sheets.append(namespace(field(r"<style>(.*?)</style>", source), scope))
        pages = re.findall(
            r'<section\b[^>]*class="page"[^>]*>.*?</section>', source, re.DOTALL
        )
        if not pages or source.count("<section") != len(pages):
            raise ValueError(f"Expected one section.page per leaf in {name}")
        return [(scope, leaf) for leaf in pages]

    leaves = load(part.source, "source-" + part.key)
    if part.key == "03":
        i = next(i for i, (_, s) in enumerate(leaves) if 'id="3-5-' in s)
        leaves[i:i] = load("chapters/03-4-model-training.html", "source-training")
    return leaves


def number(raw: str, key: str, counts: Counter[str]) -> str:
    def add(match: re.Match[str]) -> str:
        counts[key] += 1
        n = f"{key.lstrip('0')}-{counts[key]}"
        en, changes = re.subn(
            r"(<span\b[^>]*>)", rf"\g<1>Fig. {n} · ", match[2], count=1
        )
        if not changes:
            raise ValueError(f"Missing English caption for {n}")
        return f"{match[1]}图 {n} · {en}</figcaption>"

    return re.sub(r"(<figcaption\b[^>]*>)(.*?)</figcaption>", add, raw, flags=re.DOTALL)


def contents(parts: tuple[Part, ...], starts: dict[str, int]) -> str:
    rows: list[str] = []
    for part in parts:
        rows.append(
            f'<a class="toc-row" href="#part-{part.key}">'
            f'<b>{part.key}</b><span><strong>{part.zh}</strong> <em lang="en">{part.en}</em>'
            f'<small>{part.tasks}<br><span lang="en">{part.english_tasks}</span></small></span>'
            f'<span class="folio">{starts[part.key]:02d}</span></a>'
        )
    return "\n".join(rows)


def assemble(
    quick: bool, cases: Path, version: str
) -> tuple[str, list[Entry], dict[str, int], Counter[str]]:
    parts = tuple(item for item in PARTS if not quick or item.key == "A")
    checks = cast(dict[str, str], json.loads(read("assets/manifest.json")))
    if not quick and not cases.exists():
        raise FileNotFoundError(
            "Missing assets/cases/. Restore the case files or pass --cases PATH."
        )
    values = {} if quick else case_values(cases)
    pages: list[Entry] = []
    starts: dict[str, int] = {}
    counts: Counter[str] = Counter()
    sheets = [read("styles/guide.css")]
    articles: list[str] = []
    offset = 0 if quick else 3
    for part in parts:
        key = part.key
        starts[key] = offset + len(pages) + 1
        page_name = "unit" + key
        footer = (
            ("第 " + str(int(key)) + " 章" if key.isdigit() else "附录 " + key)
            + "   /   "
            + part.en.upper()
        )
        sheets.append(
            f'@page {page_name} {{ @bottom-left {{ content: "{footer}"; }} }}'
        )
        label = f"{key}   {part.zh} / {part.en}"
        articles.append(
            f'<article class="chapter" id="part-{key}" data-title="{escape(label)}" style="page:{page_name}">'
        )
        for scope, leaf in sections(part, sheets):
            sid = field(r'<section[^>]+id="([^"]+)"', leaf)
            cn = unescape(field(r"<h1>(.*?)</h1>", leaf))
            en = unescape(field(r'<div class="subtitle"[^>]*>(.*?)</div>', leaf))
            line = field(r'<div class="kicker"[^>]*>(.*?)</div>', leaf)
            line = re.sub(r"\s*·\s*\d+\s*/\s*\d+$", "", line.strip())
            prefix = line.split("·")[-1].strip() + "  " if key.isdigit() else ""
            label = escape(prefix + cn + " / " + en)
            pages.append(Entry(key, sid, cn, en, line, len(pages) + offset + 1))
            home = (
                ""
                if quick
                else (
                    '<a class="home" href="#'
                    + ("contents" if key.isdigit() else "appendices")
                    + '">目录 / Contents</a>'
                )
            )
            leaf = re.sub(
                r'<div class="kicker"[^>]*>.*?</div>',
                f'<div class="kicker">{home}{line}</div>',
                leaf,
                count=1,
                flags=re.DOTALL,
            )
            leaf = number(leaf, key, counts).replace("{{credit}}", CREDIT)
            for tag, value in values.items():
                leaf = leaf.replace("{{" + tag + "}}", escape(value))
            if "{{" in leaf:
                raise ValueError(f"Missing example value on {sid}")
            articles.append(
                f'<div class="leaf {scope}" data-title="{label}">{leaf}</div>'
            )
        articles.append("</article>")
    if not quick:
        front = (
            read("front.html")
            .replace("{{credit}}", CREDIT)
            .replace("{{chapters}}", contents(parts[:6], starts))
            .replace("{{appendices}}", contents(parts[6:], starts))
        )
        articles.insert(0, front)
    body = "\n".join(articles).replace("{{version}}", escape(version))
    ids = re.findall(r'\bid="([^"]+)"', body)
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate page anchor")
    for target in re.findall(r'href="#([^"]+)"', body):
        if target not in ids:
            raise ValueError(f"Broken reference to {target}")
    references = re.compile(r'src="\.\./assets/((?:demo|cases)/[\w-]+\.(?:png|svg))"')
    images = references.findall(body)
    assets = set(images)
    if len(re.findall(r"<img\b", body)) != len(images):
        raise ValueError("Each image must be in assets/demo/ or assets/cases/")
    if quick:
        if not all(path.startswith("demo/") for path in assets):
            raise ValueError("Only demonstration assets are allowed in the quick guide")
    elif assets != set(checks):
        raise ValueError(
            f"Reconcile the asset manifest: {sorted(assets.symmetric_difference(checks))}"
        )

    def embed(match: re.Match[str]) -> str:
        return f'src="{image_url(match[1], cases, checks)}"'

    body = references.sub(embed, body)
    if re.search(r'<img\b(?![^>]*\bsrc="data:image/)', body):
        raise ValueError("Unresolved image reference")
    sheets.append(read("styles/book.css"))
    css = "\n".join(sheets).replace(
        '"Noto Sans CJK SC",sans-serif', '"Noto Sans CJK SC","Noto Sans SC",sans-serif'
    )
    if not re.fullmatch(r"[\w. ·-]+", version):
        raise ValueError("Unexpected edition label")
    css = css.replace("{{version}}", version)
    title = (
        "日常生产快速指南 / Quick Production Guide"
        if quick
        else "用户与技术指南 / User and Technical Guide"
    )
    heading = "多通道胶囊视觉检测软件 · " + title + " · " + version
    document = f'<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8"><title>{heading}</title><style>{css}</style></head><body>{body}</body></html>'
    return document, pages, starts, counts


def build(
    output: Path, quick: bool, cases: Path, version: str, keep_html: bool
) -> None:
    if output.suffix.lower() != ".pdf":
        raise ValueError("The output filename must end in .pdf")
    document, entries, starts, counts = assemble(quick, cases, version)
    output.parent.mkdir(parents=True, exist_ok=True)
    expected = len(entries) + (0 if quick else 3)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        folder = Path(temp)
        source = folder / "index.html"
        source.write_text(document, encoding="utf-8", newline="\n")
        pdf = folder / "edition.pdf"
        # FontTools otherwise records the current time in each embedded font.
        env = os.environ.copy()
        env.setdefault("SOURCE_DATE_EPOCH", str(int(EDITION_DATE.timestamp())))
        result = subprocess.run(
            [sys.executable, "-m", "weasyprint", str(source), str(pdf)],
            check=False,
            env=env,
            capture_output=True,
        )
        errors = result.stderr.decode("utf-8", errors="replace")
        if result.returncode or "ERROR:" in errors:
            raise RuntimeError(errors[:2500])
        with pdf.open("rb") as stream:
            reader = PdfReader(stream)
            total = len(reader.pages)
            if total != expected:
                raise ValueError(
                    f"Found {total} pages instead of {expected}. Check fonts and page overflow.\n{errors[:650]}"
                )
            names = reader.named_destinations
            expected_targets = {item.anchor: item.page for item in entries}
            expected_targets.update(
                {f"part-{key}": page for key, page in starts.items()}
            )
            if not quick:
                expected_targets.update(cover=1, contents=2, appendices=3)
            for anchor, page in expected_targets.items():
                if (
                    anchor not in names
                    or reader.get_destination_page_number(names[anchor]) != page - 1
                ):
                    raise ValueError(
                        f"Misplaced section {anchor}, expected page {page}"
                    )
        index = {
            "version": version,
            "edition": "quick" if quick else "full",
            "total_pages": total,
            "chapter_starts": starts,
            "figure_counts": dict(counts),
            "sections": [asdict(page) for page in entries],
        }
        pdf.replace(output)
        if keep_html:
            source.replace(output.with_suffix(".html"))
        output.with_suffix(".index.json").write_text(
            json.dumps(index, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
    print(
        f"{output.name}: {total} pages, {sum(counts.values())} figures, {len(entries)} section targets checked."
    )


def package_sources(destination: Path, cases: Path, index: Path) -> None:
    """Archive only the named sources and reviewed assets of the full edition."""
    sources = [
        ".gitignore",
        ".gitattributes",
        "README.md",
        "LICENSE",
        "LICENSE-MIT",
        "NOTICE.md",
        "MAINTENANCE.md",
        "DOCUMENT_STANDARD.md",
        "DOCUMENT_OUTLINE.md",
        "ASSET_MANIFEST.md",
        "build_guide.py",
        "pyrightconfig.json",
        "requirements.txt",
        "front.html",
        "previews/banner.svg",
        "previews/annotation.png",
        "previews/review.png",
        "previews/report.png",
        "styles/book.css",
        "styles/guide.css",
        "assets/README.md",
        "assets/manifest.json",
        "chapters/03-4-model-training.html",
        *(part.source for part in PARTS),
    ]
    entries = {name: (ROOT / name).read_bytes() for name in sources}
    entries["edition.index.json"] = index.read_bytes()
    entries["assets/cases/case-values.json"] = case_bytes(cases, "case-values.json")
    checks = cast(dict[str, str], json.loads(entries["assets/manifest.json"]))
    for name in checks:
        entries["assets/" + name] = asset_bytes(name, cases, checks)
    entries["SHA256SUMS.txt"] = "".join(
        f"{sha256(blob).hexdigest()}  {name}\n"
        for name, blob in sorted(entries.items())
    ).encode("utf-8")
    destination.parent.mkdir(parents=True, exist_ok=True)
    stamp = (EDITION_DATE.year, EDITION_DATE.month, EDITION_DATE.day, 0, 0, 0)
    with ZipFile(destination, "x") as package:
        for name, blob in sorted(entries.items()):
            package.writestr(ZipInfo(name, stamp), blob, compress_type=ZIP_DEFLATED)
    print(f"{destination.name}: source archive, {len(entries)} entries.")


def main() -> None:
    command = argparse.ArgumentParser(description=__doc__)
    command.add_argument(
        "--quick",
        action="store_true",
        help="Print Appendix A with its own page numbers using demonstration assets only.",
    )
    command.add_argument(
        "--cases",
        "--private",
        type=Path,
        default=ROOT / "assets" / "cases",
        help="Optional case directory or source ZIP. Defaults to assets/cases/.",
    )
    command.add_argument("--version", default=VERSION)
    command.add_argument("--output", type=Path)
    command.add_argument(
        "--html",
        action="store_true",
        help="Also write an offline illustrated HTML copy.",
    )
    command.add_argument(
        "--source-zip",
        type=Path,
        help="Create a new source ZIP after successfully building the full edition.",
    )
    args = command.parse_args()
    if args.source_zip:
        if args.quick or args.source_zip.suffix.lower() != ".zip":
            command.error(
                "--source-zip requires the full edition and a .zip destination"
            )
        if args.source_zip.exists():
            command.error("Choose a new ZIP name. Existing archives are preserved.")
    name = "quick-production" if args.quick else "capsule-inspection-guide"
    where = args.output or ROOT / "output" / f"{name}.pdf"
    build(where.resolve(), args.quick, args.cases, args.version, args.html)
    if args.source_zip:
        package_sources(
            args.source_zip, args.cases, where.resolve().with_suffix(".index.json")
        )


if __name__ == "__main__":
    main()
