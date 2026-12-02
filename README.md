# 多通道胶囊视觉检测软件 · 用户与技术指南
# Multi-channel Capsule Vision Inspection · User & Technical Guide

本工程维护一份中英文同步的用户与技术指南，面向生产操作、视觉调试、设备维护及软件使用人员。正文以 Inspect、Recipe、Connections、Records 和 Cameras 五个工作区为主线，结合检测原理、模型应用、图像质量及实用操作附录。

This project maintains a bilingual Chinese–English user and technical guide, organized around the five software workspaces: Inspect, Recipe, Connections, Records and Cameras. It combines practical operation, inspection principles, model use, image quality and reference appendices.

## Working documents / 工作文件

| File | Purpose / 用途 |
| --- | --- |
| [DOCUMENT_STANDARD.md](DOCUMENT_STANDARD.md) | Editorial and collaboration rules / 编写与协作规范 |
| [DOCUMENT_OUTLINE.md](DOCUMENT_OUTLINE.md) | Bilingual chapter outline / 双语章节目录 |
| [ASSET_MANIFEST.md](ASSET_MANIFEST.md) | Illustration and screenshot plan / 素材计划 |
| [appendices/A-quick-production.html](appendices/A-quick-production.html) | Daily production procedure / 日常生产快速指南 |
| [appendices/B-new-recipe.html](appendices/B-new-recipe.html) | New product recipe procedure / 新产品配方建立与验证 |
| [appendices/C-model-update.html](appendices/C-model-update.html) | Model update and annotation checklist / 模型更新与标注准则检查 |
| [appendices/D-camera-maintenance.html](appendices/D-camera-maintenance.html) | Camera maintenance and recovery / 相机维护与恢复检查 |
| [appendices/E-troubleshooting.html](appendices/E-troubleshooting.html) | Troubleshooting by symptom / 常见现象与问题排查 |
| [appendices/F-parameters-glossary.html](appendices/F-parameters-glossary.html) | Parameters and glossary / 参数与中英文术语 |
| [chapters/01-overview.html](chapters/01-overview.html) | Overview / 软件概述 |
| [chapters/02-inspect.html](chapters/02-inspect.html) | Production inspection and statistics / 生产检测与统计 |
| [chapters/03-recipe-part1.html](chapters/03-recipe-part1.html) | Recipe chapter, sections 3.1–3.3 and 3.5–3.8 / 产品配方正文第一批 |
| [chapters/03-4-model-training.html](chapters/03-4-model-training.html) | Defect definition, annotation and model training / 缺陷定义与模型训练 |
| [chapters/04-connections.html](chapters/04-connections.html) | Connections and communication / 设备连接与通信 |
| [chapters/05-records.html](chapters/05-records.html) | Production records and quality analysis / 生产记录与质量分析 |
| [chapters/06-cameras.html](chapters/06-cameras.html) | Cameras, ROI and optical imaging / 相机、ROI 与光学成像 |
| [styles/guide.css](styles/guide.css) | Shared print stylesheet / 共用排版样式 |
| [assets/README.md](assets/README.md) | Local image dependencies / 本地素材依赖 |

## Current focus / 当前工作

**v0.9.1 · 2026-12-02** — Complete 94-page bilingual internal review edition: Chapters 1–6 and Appendices A–F. Case examples are integrated into the main chapters. The complete editorial source package includes the assembly script, all referenced local presentation assets and the page index. The public repository contains the editorial text and shared styles, not the restricted assets or full internal PDF.

**v0.9.1 · 2026-12-02** — 已完成 94 页双语内部审阅版，包含第 1–6 章和附录 A–F，缺陷案例并入正文。完整编辑源包包含统一构建脚本、实际引用的本地素材及页码索引。公开仓库保留可公开的正文与排版规范，不收录受限素材及完整内部 PDF。

v0.9.1 updates the interface language and LTR/RTL description in §1.2.3; all screenshots and other chapter content are retained.

v0.9.1 更新第 1.2.3 节多语言及 LTR/RTL 布局说明；保留全部截图及其余正文。

Next: review the integrated edition, complete high-value screenshots where available, and confirm image publication permission. See [MAINTENANCE.md](MAINTENANCE.md).

下一步：审阅完整合订稿、按实际价值补充必要截图、确认素材公开许可。长期维护见 [MAINTENANCE.md](MAINTENANCE.md)。

## Build / 构建

For the complete PDF, use the matching full editorial source ZIP and run `python build_guide.py --output capsule-inspection-guide.pdf`. The script regenerates cover, contents, continuous folios, figure numbers and bookmarks. The complete ZIP is maintained separately from this public repository.

完整 PDF：解压最新版完整编辑源包后，运行 `python build_guide.py --output capsule-inspection-guide.pdf`。封面、目录、连续页码、图号与书签自动生成。完整源包与公开仓库分开维护。

Use HTML/CSS and WeasyPrint with locally installed Noto Sans CJK SC fonts. With the matching local images from the editorial source package in `assets/`:

```sh
weasyprint appendices/A-quick-production.html appendix-A.pdf
weasyprint appendices/B-new-recipe.html appendix-B.pdf
weasyprint appendices/C-model-update.html appendix-C.pdf
weasyprint appendices/D-camera-maintenance.html appendix-D.pdf
weasyprint appendices/E-troubleshooting.html appendix-E.pdf
weasyprint appendices/F-parameters-glossary.html appendix-F.pdf
weasyprint chapters/01-overview.html chapter-01.pdf
weasyprint chapters/02-inspect.html chapter-02.pdf
weasyprint chapters/03-recipe-part1.html chapter-03-part1.pdf
weasyprint chapters/03-4-model-training.html chapter-03-section-4.pdf
weasyprint chapters/04-connections.html chapter-04.pdf
weasyprint chapters/05-records.html chapter-05.pdf
weasyprint chapters/06-cameras.html chapter-06.pdf
```

使用 HTML/CSS 与 WeasyPrint 构建，需本地安装 Noto Sans CJK SC，并将编辑素材包中的配套图片放入 `assets/`。公开仓库不含尚未确认公开许可的素材。第 4 章与附录 E 不依赖图片，可直接构建。

Read the working documents before editing. Keep Chinese and English synchronized. Use only material cleared for public sharing in this repository.

编辑前阅读上述工作文件。中英文同步维护，仓库仅收录适合公开共享的素材。
