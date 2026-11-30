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
| [chapters/02-inspect.html](chapters/02-inspect.html) | Production inspection and statistics / 生产检测与统计 |
| [chapters/03-recipe-part1.html](chapters/03-recipe-part1.html) | Recipe chapter, sections 3.1–3.3 and 3.5–3.8 / 产品配方正文第一批 |
| [chapters/03-4-model-training.html](chapters/03-4-model-training.html) | Defect definition, annotation and model training / 缺陷定义与模型训练 |
| [chapters/04-connections.html](chapters/04-connections.html) | Connections and communication / 设备连接与通信 |
| [chapters/05-records.html](chapters/05-records.html) | Production records and quality analysis / 生产记录与质量分析 |
| [chapters/06-cameras.html](chapters/06-cameras.html) | Cameras, ROI and optical imaging / 相机、ROI 与光学成像 |
| [styles/guide.css](styles/guide.css) | Shared print stylesheet / 共用排版样式 |
| [assets/README.md](assets/README.md) | Local image dependencies / 本地素材依赖 |

## Current focus / 当前工作

Phase 2 sample approved. Appendices A–E have bilingual editorial versions (20 pages in total). Chapter 3 has complete editorial coverage of sections 3.1–3.8 (24 pages in two parts; insert section 3.4 between sections 3.3 and 3.5 at assembly). The model-training section uses existing labels as examples and teaches annotation consistency, grouped dataset splits and evaluation. Chapter 6 now has a 13-page bilingual editorial version covering sections 6.1–6.4. Chapter 2 now has a nine-page bilingual editorial version covering sections 2.1–2.4. Chapter 5 now has a ten-page bilingual editorial version covering records, reports and quality analysis. Chapter 4 now has a six-page bilingual editorial version. Next focus: the introductory chapter and Appendix F (parameters and bilingual glossary), followed by integrated review and assembly. Camera-utility settings, hardware-specific procedures and real-image publication clearance remain pending.

Phase 2 样稿风格已确定。附录 A–E 已形成双语编辑版（共 20 页）。第 3 章 3.1–3.8 已全部形成编辑稿（两部分共 24 页，整合时将 3.4 插入 3.3 和 3.5 之间）。模型训练部分以现有标签为实例，重点介绍标注一致性、按组划分数据和评价方法。第 6 章 6.1–6.4 已形成十三页双语编辑稿。第 2 章 2.1–2.4 已形成九页双语编辑稿。第 5 章已形成十页双语编辑稿，涵盖记录、报告及质量分析。第 4 章已形成六页双语编辑稿。下一步完成软件概述及附录 F（参数与中英文术语），随后进行整合审阅与构建。相机参数工具、硬件维护细节及真实图像公开许可仍待确认。

## Build / 构建

Use HTML/CSS and WeasyPrint with locally installed Noto Sans CJK SC fonts. With the matching local images from the editorial source package in `assets/`:

```sh
weasyprint appendices/A-quick-production.html appendix-A.pdf
weasyprint appendices/B-new-recipe.html appendix-B.pdf
weasyprint appendices/C-model-update.html appendix-C.pdf
weasyprint appendices/D-camera-maintenance.html appendix-D.pdf
weasyprint appendices/E-troubleshooting.html appendix-E.pdf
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
