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
| [appendices/D-camera-maintenance.html](appendices/D-camera-maintenance.html) | Camera maintenance and recovery (editorial draft) / 相机维护与恢复检查（编辑稿） |
| [styles/guide.css](styles/guide.css) | Shared print stylesheet / 共用排版样式 |
| [assets/README.md](assets/README.md) | Local image dependencies / 本地素材依赖 |

## Current focus / 当前工作

Phase 2 sample approved. Appendices A and B have four-page illustrated editorial versions. Phase 3A.3: Appendix D has a bilingual text draft; collect the Cameras screenshots and imaging references, then complete its illustrated layout. Camera-utility and hardware maintenance details await equipment-specific confirmation.

Phase 2 样稿风格已确定。附录 A、B 已形成四页图文编辑版。Phase 3A.3 附录 D 已形成双语文字初稿；接下来补齐相机页面与成像参考素材，完善图文版。相机参数工具及硬件维护细节待现场确认。

## Build / 构建

Use HTML/CSS and WeasyPrint with locally installed Noto Sans CJK SC fonts. With the matching local images from the editorial source package in `assets/`:

```sh
weasyprint appendices/A-quick-production.html appendix-A.pdf
weasyprint appendices/B-new-recipe.html appendix-B.pdf
weasyprint appendices/D-camera-maintenance.html appendix-D.pdf
```

使用 HTML/CSS 与 WeasyPrint 构建，需本地安装 Noto Sans CJK SC，并将编辑素材包中的配套图片放入 `assets/`。公开仓库不含尚未确认公开许可的素材。

Read the working documents before editing. Keep Chinese and English synchronized. Use only material cleared for public sharing in this repository.

编辑前阅读上述工作文件。中英文同步维护，仓库仅收录适合公开共享的素材。
