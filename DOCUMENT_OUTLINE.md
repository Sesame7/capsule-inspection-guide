# 双语页码索引 / Page guide

[项目首页](README.md) · [完整手册 PDF](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/capsule-inspection-guide-v0.10.pdf) · [四页生产速查 PDF](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/quick-production-v0.10.pdf) · [配图索引](assets/README.md)

**v0.10** · 第 1 页为封面，第 2、3 页分别为正文和附录目录。点击 PDF 目录或书签可直接跳转。表内的 ID 可用于搜索源文件，也可在离线 HTML 文件名后加上 <code>#</code> 和 ID 定位页面，例如 <code>capsule-inspection-guide-v0.10.html#3-4-3d</code>。

Pages 2 and 3 link to the main chapters and appendices. The IDs below also work as anchors in the offline HTML. Appendix A, pages 74–77, is available separately with pages numbered 1–4.

[01 软件概述](#overview) · [02 生产检测](#inspect) · [03 产品配方与视觉算法](#recipe) · [04 设备连接与通信](#connections) · [05 生产记录与质量分析](#records) · [06 相机与视觉系统](#cameras)

[A 日常生产快速指南](#production) · [B 新产品配方建立与验证](#changeover) · [C 模型更新与标注准则检查](#update) · [D 相机维护与恢复检查](#recovery) · [E 常见现象与问题排查](#troubleshooting) · [F 参数与中英文术语](#glossary)

<a name="overview"></a>

## 01 软件概述 / Overview

工作区、账户、权限和语言 · Navigation, accounts, access and language

[编辑源 / Source](chapters/01-overview.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 04 | 1.1 | 软件概述 | Overview | `ch01-1` |
| 05 | 1.2.1 | 界面与导航 | Interface and Navigation | `ch01-2` |
| 06 | 1.2.2–1.2.3 | 用户、权限与语言 | Accounts, permissions and language | `ch01-3` |
| 07 | 1.3 | 开始使用 | Getting Started | `ch01-4` |

<a name="inspect"></a>

## 02 生产检测 / Inspect

四次曝光、启停、批号和计数 · Exposures, start and stop, batch IDs and counts

[编辑源 / Source](chapters/02-inspect.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 08 | 2.1.1 | 生产检测 | Inspect · Production workspace | `sec-2-1-1` |
| 09 | 2.1.2 | 检测通道与相机 | Inspection Channels and Cameras | `sec-2-1-2` |
| 10 | 2.2.1 | 双光学视图与四次曝光 | Dual Optical Views and Four Exposures | `sec-2-2-1` |
| 11 | 2.2.2 | 从图像到检测结果 | From Images to Inspection Decisions | `sec-2-2-2` |
| 12 | 2.2.3 | 结果合并与状态指示 | Reading the four exposure indicators | `sec-2-2-3` |
| 13 | 2.3.1–2.3.2 | 配方与生产批次 | Choosing a recipe and setting a batch | `sec-2-3-1` |
| 14 | 2.3.3 | 启动、运行与停止 | Start, monitor and stop | `sec-2-3-3` |
| 15 | 2.4.1 | 周期、组、运行与批次 | Cycles, Groups, Runs and Batches | `sec-2-4-1` |
| 16 | 2.4.2 | 生产统计与合格率 | Reading counts and calculating pass rate | `sec-2-4-2` |

<a name="recipe"></a>

## 03 产品配方与视觉算法 / Recipe and vision algorithms

模型、标注、面积、尺寸、颜色与验证 · Models, annotation, area, size, color and validation

[编辑源 / Source](chapters/03-recipe-part1.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 17 | 3.1.1 | 产品配方 | Product Recipe | `3-1-1` |
| 18 | 3.1.2–3.1.3 | 配方的建立与应用 | Creating and Applying Recipes | `3-1-2` |
| 19 | 3.2.1–3.2.3 | 模型管理与适用性 | Model Management and Suitability | `3-2` |
| 20 | 3.3.1–3.3.2 | 深度学习图像分割 | Deep Learning Image Segmentation | `3-3-1` |
| 21 | 3.3.3 | 从全图推理到通道判定 | From Full-image Inference to Channel Decisions | `3-3-3` |

<a name="training"></a>

### 3.4 缺陷标注与模型训练 / Annotation and training

[编辑源 / Source](chapters/03-4-model-training.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 22 | 3.4.1 | 缺陷定义与检测目标 | Defect Definition and Inspection Objectives | `3-4-1` |
| 23 | 3.4.2 | 按可见特征设计标签 | Designing Defect Labels | `3-4-2` |
| 24 | 3.4.3 | 标注范围与边界 | Annotation Extent and Boundaries | `3-4-3a` |
| 25 | 3.4.3 | 整体形态与局部异常 | Overall Shape and Local Defects | `3-4-3b` |
| 26 | 3.4.3 | 不同光学视图中的一致性 | Consistency Across Optical Views | `3-4-3c` |
| 27 | 3.4.3 | 白色胶囊的双视图标注 | Annotating a white capsule in two optical views | `3-4-3d` |
| 28 | 3.4.4 | 准备训练数据 | Preparing Training Data | `3-4-4a` |
| 29 | 3.4.4 | 数据集划分与独立评估 | Dataset Splits and Independent Evaluation | `3-4-4b` |
| 30 | 3.4.5 | 自动标注与人工复核 | Assisted Annotation and Review | `3-4-5a` |
| 31 | 3.4.5 | 训练配置与训练结果 | Training Configuration and Results | `3-4-5b` |
| 32 | 3.4.6 | 从图像到区域的模型评价 | Evaluating Images, Regions and Pixels | `3-4-6a` |
| 33 | 3.4.6 | 理解精确率、召回率与重合 | Understanding Precision, Recall and Overlap | `3-4-6b` |
| 34 | 3.4.6 | 通过具体预测结果改进模型 | Improving Models Through Prediction Review | `3-4-6c` |
| 35 | 3.4.7 | 模型导出、部署与复测 | Model Export, Deployment and Retesting | `3-4-7` |

### 3.5–3.8 配方调试与验证 / Recipe tuning and validation

[编辑源 / Source](chapters/03-recipe-part1.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 36 | 3.5.1–3.5.2 | 缺陷类别及最小面积 | Defect Labels and Minimum Area | `3-5-1` |
| 37 | 3.5.3 | 面积设置与检测效果 | Area Settings and Inspection Performance | `3-5-3` |
| 38 | 3.6.1–3.6.2 | 存在性与长度检测 | Occupancy and Length Inspection | `3-6-1` |
| 39 | 3.6.3–3.6.4 | 颜色检测与参考图调试 | Color Inspection and Reference-image Tuning | `3-6-3` |
| 40 | 3.7 | 图像存档与工艺参数 | Image archiving and process parameters | `3-7` |
| 41 | 3.8.1–3.8.2 | 新规格验证与优化 | Validating a New Product Recipe | `3-8` |

<a name="connections"></a>

## 04 设备连接与通信 / Connections and communication

结果上报、状态、报警和工艺参数 · Reporting, status, alarms and process parameters

[编辑源 / Source](chapters/04-connections.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 42 | 4.1.1 | 设备连接与通信 | Connections and communication | `sec-4-1-1` |
| 43 | 4.1.2 | 网络参数与协议 | Network Settings and Protocols | `sec-4-1-2` |
| 44 | 4.2.1 | 检测结果发送 | Result Reporting | `sec-4-2-1` |
| 45 | 4.2.2 | 状态与报警 | Status and Alarm Monitoring | `sec-4-2-2` |
| 46 | 4.2.3 | 常用通信检查 | Basic Connection Checks | `sec-4-2-3` |
| 47 | 4.3.1 | 工艺参数与设备通信 | Process Parameters and Communication | `sec-4-3-2` |

<a name="records"></a>

## 05 生产记录与质量分析 / Records and quality analysis

批次复核、图像回看、报告与误漏检 · Batch review, images, reports and inspection errors

[编辑源 / Source](chapters/05-records.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 48 | 5.1.1 | 查找生产记录 | Finding a production record | `sec-5-1-1` |
| 49 | 5.1.2 | 批次与运行记录 | Batches and runs | `sec-5-1-2` |
| 50 | 5.1.3 | 批次复核与签名 | Reviewing and signing a batch summary | `sec-5-1-3` |
| 51 | 5.2.1 | NG 胶囊与多次曝光 | NG Capsules and Multiple Exposures | `sec-5-2-1` |
| 52 | 5.2.2 | 面积过滤与排序 | Reviewing area exclusions and sorting by label | `sec-5-2-2` |
| 53 | 5.2.3 | 周期记录与原图 | Tracing a cycle to its original image | `sec-5-2-3` |
| 54 | 5.3.1 | 生产报告 | Batch production report | `sec-5-3-1` |
| 55 | 5.3.2 | 缺陷分类报告 | Defect classification report | `sec-5-3-2` |
| 56 | 5.3.3 | 审计与报警记录 | Audit and alarm history | `sec-5-3-3` |
| 57 | 5.3.4 | 报告范围、语言与文件认证 | Report scope, language and file certification | `sec-5-3-4` |
| 58 | 5.4.1 | 合格率、误检与漏检 | Pass Rate, False Positives and False Negatives | `sec-5-4-1` |
| 59 | 5.4.2 | 按缺陷类别分析 | Defect-based Analysis | `sec-5-4-2` |
| 60 | 5.4.3 | 比较模型和配方变更 | Comparing Models and Recipes | `sec-5-4-3` |

<a name="cameras"></a>

## 06 相机与视觉系统 / Cameras and vision system

相机映射、通道区域与成像质量 · Camera mapping, channel ROIs and image quality

[编辑源 / Source](chapters/06-cameras.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 61 | 6.1.1 | 相机与视觉系统 | Cameras and Vision System | `6-1-1` |
| 62 | 6.1.2 | 相机发现与连接 | Camera Discovery and Connection | `6-1-2` |
| 63 | 6.1.3 | 图像来源与预览 | Image Sources and Preview | `6-1-3` |
| 64 | 6.2.1 | 通道区域与图像坐标 | Channel Regions and Image Coordinates | `6-2-1` |
| 65 | 6.2.2–6.2.3 | 区域调整与配置应用 | ROI Adjustment and Configuration | `6-2-2` |
| 66 | 6.3.1 | 光学成像的组成 | Optical Imaging Components | `6-3-1` |
| 67 | 6.3.2 | 曝光、增益与运动模糊 | Exposure, Gain and Motion Blur | `6-3-2` |
| 68 | 6.3.3 | 对焦、光圈与景深 | Focus, Aperture and Depth of Field | `6-3-3` |
| 69 | 6.3.4 | 视野、分辨率与像素尺度 | Field of View, Resolution and Pixel Scale | `6-3-4` |
| 70 | 6.3.5 | 光照、反光与颜色 | Lighting, Reflections and Color | `6-3-5` |
| 71 | 6.3.6 | 相机参数与配置管理 | Camera Parameters and Configuration | `6-3-6` |
| 72 | 6.4.1–6.4.2 | 日常成像检查与维护 | Routine Imaging Checks and Care | `6-4-1` |
| 73 | 6.4.3–6.4.4 | 相机更换与恢复验证 | Camera Replacement and Recovery | `6-4-3` |

<a name="production"></a>

## A 日常生产快速指南 / Quick production guide

开班前核对、运行监控和交接 · Pre-start checks, monitoring and handover

[编辑源 / Source](appendices/A-quick-production.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 74 | A-1 | 日常生产快速指南 | Quick Production Guide · Before starting | `A-1` |
| 75 | A-2 | 启动与监控 | Start and monitor inspection | `A-2` |
| 76 | A-3 | 停机与批次交接 | Stop inspection and hand over a batch | `A-3` |
| 77 | A-4 | 回看缺陷与导出报告 | Review defects and export reports | `A-4` |

<a name="changeover"></a>

## B 新产品配方建立与验证 / New recipe setup and validation

换型、设置规则和验证样品 · Changeovers, inspection rules and sample trials

[编辑源 / Source](appendices/B-new-recipe.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 78 | B-1 | 新产品配方建立与验证 | New Product Recipe Setup and Validation | `B-1` |
| 79 | B-2 | 设置产品检测规则 | Set Product Inspection Rules | `B-2` |
| 80 | B-3 | 保存与应用配方 | Save and Apply the Recipe | `B-3` |
| 81 | B-4 | 验证检测效果 | Verify Inspection Performance | `B-4` |

<a name="update"></a>

## C 模型更新与标注准则检查 / Model update and annotation checklist

准备样本、复核标注、验证与部署 · Sampling, label review, validation and deployment

[编辑源 / Source](appendices/C-model-update.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 82 | C-1 | 模型更新与标注准则检查 | Model Update and Annotation Checklist | `C-1` |
| 83 | C-2 | 标注复核与训练 | Annotation Review and Training | `C-2` |
| 84 | C-3 | 模型验证与部署 | Model Evaluation and Deployment | `C-3` |

<a name="recovery"></a>

## D 相机维护与恢复检查 / Camera maintenance and recovery

检查成像、相机更换和恢复生产 · Checking images, replacing cameras and resuming work

[编辑源 / Source](appendices/D-camera-maintenance.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 85 | D-1 | 相机维护与恢复检查 | Camera Maintenance and Recovery Checklist | `D-1` |
| 86 | D-2 | 图像质量检查示例 | Image Quality Examples | `D-2` |
| 87 | D-3 | 相机连接与图像查看 | Camera Connection and Image Review | `D-3` |
| 88 | D-4 | 通道 ROI 与设备映射 | Channel ROIs and Device Assignment | `D-4` |
| 89 | D-5 | 相机更换与恢复 | Camera Replacement and Recovery | `D-5` |

<a name="troubleshooting"></a>

## E 常见现象与问题排查 / Troubleshooting by symptom

按现象查找检查项与处置建议 · Find checks and actions for a specific symptom

[编辑源 / Source](appendices/E-troubleshooting.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 90 | E-1 | 常见现象与问题排查 | Troubleshooting by Symptom | `E-1` |
| 91 | E-2 | 图像与相机 | Images and Cameras | `E-2` |
| 92 | E-3 | 检测结果与参数 | Inspection Results and Settings | `E-3` |
| 93 | E-4 | 通信、记录与报告 | Communication, records and reports | `E-4` |

<a name="glossary"></a>

## F 参数与中英文术语 / Parameters and bilingual glossary

单位、计数口径和评价指标 · Units, counting rules and evaluation metrics

[编辑源 / Source](appendices/F-parameters-glossary.html)

| 页 / p. | 节 / § | 中文 | English | ID |
| ---: | --- | --- | --- | --- |
| 94 | F-1 | 参数与中英文术语 | Parameters and Bilingual Glossary | `F-1` |
| 95 | F-2 | 配方与检测参数 | Recipe and Inspection Parameters | `F-2` |
| 96 | F-3 | 图像、区域与测量 | Images, Regions and Measurement | `F-3` |
| 97 | F-4 | 设备连接与通信 | Connections and Communication | `F-4` |
| 98 | F-5 | 模型与质量评价 | Model and Quality Evaluation | `F-5` |
