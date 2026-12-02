# 文档维护与导出 / Maintenance and Export

Baseline: **v0.9.1 · 2026-12-02 · 94-page bilingual internal review**.

## 工作基线 / Working baseline

- 本仓库维护可公开的中英文正文、章节目录、素材索引及共享排版样式。
- 最新完整编辑源包另行保管：其中含全部实际引用的图片/图表、HTML、共享样式、`build_guide.py`、依赖清单与页码索引。
- 本版完整源包和 PDF 含真实检测资料及第三方工具截图，不提交到公开仓库；对外发布前确认素材许可。

Use the latest complete local editorial source package for full PDF generation. Keep restricted images, reports and internal PDFs out of this public repository.

## 局部维护 / Local changes

1. Read `DOCUMENT_STANDARD.md`, `DOCUMENT_OUTLINE.md` and the relevant chapter. When changing software semantics, verify against the actual software and its current contract.
2. Edit the corresponding bilingual HTML in `chapters/` or `appendices/`. Keep the Chinese and English aligned and retain chapter anchors.
3. Review affected cross-references and appendices; update the source package as well as any publishable text in this repository.
4. Rebuild the whole guide and check pagination, diagrams, figure captions, contents links and bookmarks.

## 完整导出 / Full export

Unzip the latest complete editorial source package. Install Python 3, Noto Sans CJK SC and WeasyPrint platform dependencies, then run from the source directory:

```sh
python -m pip install -r requirements.txt
python build_guide.py --output capsule-inspection-guide.pdf --version "2026.12 · v0.9.1"
```

The script assembles section 3.4 between sections 3.3 and 3.5, generates cover/contents, figure numbers, continuous page numbers and bookmarks, and writes a JSON page index. When chapters are added or removed, also update the builder's PARTS and TITLES and its contents layout. A fresh conversation may use this repository link plus the current complete source package and the requested change; it need not inherit the original discussion.

## 审阅状态 / Review status

The updated v0.9.1 integrated edition is available locally. Its changes are limited to §1.2.3 and edition metadata; existing screenshots are retained. Connections, Cycles, alarm/audit and account-menu screenshots may be supplemented where useful. Camera-specific maintenance details and image publication rights remain subject to confirmation. Preserve the existing editorial rule: concise positive descriptions, verified operating semantics, and no invented interface or results.
