[![多通道胶囊视觉检测软件 · 用户与技术指南 v0.10 | Multi-channel Capsule Vision Inspection · User & Technical Guide](previews/banner.svg)](https://github.com/Sesame7/capsule-inspection-guide/releases/tag/v0.10)

**[完整手册 · 98 页 PDF](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/capsule-inspection-guide-v0.10.pdf)**　·　**[生产速查 · 4 页 PDF](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/quick-production-v0.10.pdf)**　·　[离线 HTML](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/capsule-inspection-guide-v0.10-offline.zip)　·　[双语目录](DOCUMENT_OUTLINE.md)　·　[全部文件与校验值](https://github.com/Sesame7/capsule-inspection-guide/releases/tag/v0.10)

从开班检查到批次复核，沿着一粒胶囊的检测记录，读懂图像、判定和报告。六章正文与六份附录中英对照，附录 A 可单独打印，放在操作台旁。

Follow a capsule from camera images to the batch report. The **[bilingual handbook](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/capsule-inspection-guide-v0.10.pdf)** pairs Chinese and English on every page. Print the **[four-page quick guide](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/quick-production-v0.10.pdf)** for start-up, monitoring and handover.

## 两次检出，为什么只记一个 NG？

**Why do two detections count as one NG position?**

[![演示批次 DEMO-024 中 CH03 的四次曝光。第二、第四次均标出 Spot 251 px²。Four exposures of one capsule with two Spot detections.](assets/demo/gallery-top.png)](assets/demo/gallery-top.png)

从左到右是同一组、同一通道 **CH03** 的四次曝光。第 2、4 次都标出了斑点。软件将四次结果合并到同一个检测位置，因此批次只增加 **1 个 NG**。在同一演示批次中，**CH08** 的斑点只有 38 px²，低于该配方的 60 px² 门限，最终为 OK。两种情况分别可以在缺陷分类报告和面积过滤记录中复查。

The four images show one position in a single inspection group. Exposures 2 and 4 both show a spot on **CH03**. The report counts that position once. On **CH08**, a 38 px² spot fell below the demo recipe’s 60 px² threshold. The area filter lets the operator review why this position passed.

[查看演示数据与计算过程 / Check the example](ASSET_MANIFEST.md)　·　[四次曝光 / Exposures · pp. 10–12](DOCUMENT_OUTLINE.md#inspect)　·　[复核与报告 / Review · pp. 51–55](DOCUMENT_OUTLINE.md#records)

## 试读三页 / Inside the guide

| 27 · 双视图标注 | 52 · 面积过滤 | 54 · 生产报告 |
| :---: | :---: | :---: |
| [![白色胶囊在上下视图中的标注。Annotating a white capsule.](previews/annotation.png)](previews/annotation.png) | [![复查门限以下的斑点。Reviewing a filtered spot.](previews/review.png)](previews/review.png) | [![从报告复核计数与合格率。Checking the pass rate.](previews/report.png)](previews/report.png) |
| 两个视图怎么画边界？<br>How do I label both views? | 为什么有标记仍是 OK？<br>Why did this position pass? | 合格率的分母是什么？<br>Which positions count? |

## 按任务查阅 / Find a task

| 现场任务 / Task | 正文 / Chapters | 速查 / Checklists |
| --- | --- | --- |
| 开班、监控和交接 / Run a batch | [概述与检测 · 04–16](DOCUMENT_OUTLINE.md#overview) | [A · 日常生产 · 74–77](DOCUMENT_OUTLINE.md#production) |
| 新产品换型 / Set up a recipe | [配方与检测规则 · 17–41](DOCUMENT_OUTLINE.md#recipe) | [B · 配方验证 · 78–81](DOCUMENT_OUTLINE.md#changeover) |
| 标注与验证 / Review an inspection model | [模型训练 · 22–35](DOCUMENT_OUTLINE.md#training) | [C · 模型更新 · 82–84](DOCUMENT_OUTLINE.md#update) |
| 核对通信和报警 / Check PLC signals | [连接与通信 · 42–47](DOCUMENT_OUTLINE.md#connections) | [E · 按现象排查 · 90–93](DOCUMENT_OUTLINE.md#troubleshooting) |
| 核对批次和报表 / Reconcile a report | [记录与质量分析 · 48–60](DOCUMENT_OUTLINE.md#records) | [F · 参数与术语 · 94–98](DOCUMENT_OUTLINE.md#glossary) |
| 检查成像和通道 / Check cameras and ROIs | [相机与成像 · 61–73](DOCUMENT_OUTLINE.md#cameras) | [D · 相机恢复 · 85–89](DOCUMENT_OUTLINE.md#recovery) |

## 版本与维护 / Edition and maintenance

**[v0.10](https://github.com/Sesame7/capsule-inspection-guide/releases/tag/v0.10) · 2026-12-28 · 按需维护 / Maintained as needed**

[检测软件](https://github.com/Sesame7/capsule-vision-inspection)的操作流程、判定规则或报告口径变化时，更新对应章节和速查。演示批次用于解释统计方法，产品验收以实际验证为准。

The repository contains all illustrations, measurements, HTML, styles and build code for this edition. Both PDFs build from the same sources. The [offline ZIP](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/capsule-inspection-guide-v0.10-offline.zip) opens in a browser after extraction.

[构建与发布 / Build](MAINTENANCE.md)　·　[编辑规范 / Style](DOCUMENT_STANDARD.md)　·　[配图索引 / Images](assets/README.md)　·　[完整源包 / Source ZIP](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/capsule-inspection-guide-v0.10-source.zip)

## 许可与素材 / Reuse

[下载附署名和许可的 v0.10 手册、速查及源文件 / Download v0.10 with credits, licenses and sources](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/capsule-inspection-guide-v0.10-with-notices.zip)

手册与速查的原创文字采用 [CC BY 4.0](LICENSE)，构建脚本采用 [MIT](LICENSE-MIT)。截图、实拍图、图形和案例数据的使用范围另见[素材说明与署名示例](NOTICE.md)。

The original handbook and quick guide text is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The build script uses [MIT](LICENSE-MIT). For images, diagrams and case data, see [asset scope and sample credit](NOTICE.md).
