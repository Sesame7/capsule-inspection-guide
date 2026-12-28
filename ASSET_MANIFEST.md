# 图像与示例数据 / Illustrations and examples

[项目首页](README.md) · [逐图索引与旧名映射](assets/README.md) · [配图 SHA-256](assets/manifest.json) · [构建方法](MAINTENANCE.md) · [素材授权范围 / Reuse](NOTICE.md)

## 演示批次 / DEMO-024

在四次曝光模式下，两组各 30 个位置，共 60 个位置。软件记录 54 个 OK、2 个 NG、4 个 EMPTY。计算合格率时排除空位，分母为 56。**54 ÷ (54 + 2) = 96.43%**。这个数值表示演示批次的合格率。评估误检与漏检还需参考标签和独立样本。

Two groups contain 60 positions. Excluding four empty positions leaves 56 inspected. The batch pass rate is **54 / 56 = 96.43%**. Measuring model accuracy also requires independently verified labels.

[NG 列表](assets/demo/gallery-rows.png)中的 **Group 5** 表示该组从周期 5 开始。它是这次运行的第二组，包括周期 5–8。[周期记录](assets/demo/cycle-ng.png)中的周期 6、8 对应这组的第 2、4 次曝光，详见手册第 53 页。

**Group 5** identifies the group by its first cycle. This is the second group in the run, covering cycles 5–8. The two flagged cycles, 6 and 8, correspond to exposures 2 and 4.

| 第二组 / Second group | 复查依据 / Evidence | 如何计数 / Counting rule |
| --- | --- | --- |
| CH03 · Spot | [第 2 和 4 次曝光均显示 251 px²](assets/demo/gallery-top.png) | 同一位置只增加 1 个 NG 和 1 次 Spot。Two exposures, one affected position. |
| CH17 · Break | 第 4 次曝光的上下视图均有检出。见第 55 页及[周期 8 的通道结果](assets/demo/cycle-grid.png) | 同一位置只增加 1 个 NG 和 1 次 Break。Two views, one affected position. |
| CH08 · OK | [第 3 次曝光的 Spot 为 38 px²](assets/demo/filtered-top.png) | 面积低于本例的 60 px² 门限。可在面积过滤中复查。Below threshold, counted as OK. |

[运行状态 / Run](assets/demo/running.png) → [批次汇总 / Batch](assets/demo/batch-summary.png) → [生产报告 / Production report](assets/demo/report-batch.png) · [缺陷分类报告 / Defect report](assets/demo/report-defects.png)

一次 NG 可以同时涉及多个有效类别。按类别统计时，同一位置的同一类别只计一次。不同类别的计数之和可能大于 NG 位置数。

A position can have several defect categories. Each category counts at most once per position, so totals across categories can exceed the number of NG positions.

## 素材来源 / Sources

| 位置 / Location | 取材方法与用途 / Origin and use |
| --- | --- |
| [assets/demo/](assets/demo/) | 38 张 PNG。独立配置下运行检测软件，使用模拟相机、通信、账户和演示数据。英文浅色界面，1080 × 1920，DPR 1。包括从本批次实际导出的两份 PDF 报告节选。 |
| [assets/cases/](assets/cases/) | 42 张 PNG 和 2 张 SVG。沿用此前版本中的检测实拍、工具截图、训练示例及评价图。相同文件共用一份，[旧文件名映射](assets/README.md)保留追溯关系。 |
| [case-values.json](assets/cases/case-values.json) | 第 51 页历史案例中的 Hair 37 px² 和 Dent 85, 17 px²。图像与测量标签属于同一历史记录，独立于 DEMO-024。 |
| [封面](front.html)与[章节](chapters/) | 版面、流程、光学和标注示意使用 HTML、CSS 与内联 SVG。第 27 页的白色胶囊是教学示意图。 |
| [previews/](previews/) | 首页横幅沿用封面图形，三张 PNG 是本版 PDF 的第 27、52、54 页。 |

The 38 demo images include application screenshots and report excerpts. The 44 case illustrations retain earlier photographs, training examples and diagrams. The measured Hair and Dent values on page 51 belong to a separate historical example. The white capsule on page 27 illustrates an annotation decision.

演示输入用于说明软件的操作与统计口径。图中的门限、模拟事件和报告仅适用于本例。产品验收、设备调试和生产设置应使用经过现场验证的样本与参数。

Demo thresholds, events and reports illustrate the workflow. Use validated samples and settings for each product.

## 替换图片 / Replacing an image

1. 从[图像索引](assets/README.md)查全部使用页，核对标签、来源和对应的中英文图注。
2. 对新素材检查公开范围、标识信息、画面裁切和拍摄条件。保留必要的工具标识。无需发布完整工程、模型权重、原始数据库或未使用的采集图。
3. 只为已复核的文件更新 [manifest.json](assets/manifest.json) 中对应的 SHA-256。更换同一批次的示例时，核对界面、报告和附录中的数字。
4. [重新构建](MAINTENANCE.md)并检查全部受影响页面。正文和附录 A 采用同一份图像源。

Review every use of a replacement, update its checksum and rebuild both editions. Keep screenshots, reports and bilingual captions consistent.
