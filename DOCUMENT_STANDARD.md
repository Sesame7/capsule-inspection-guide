# 编写规范 / Editorial standard

[项目首页](README.md) · [双语目录](DOCUMENT_OUTLINE.md) · [图像来源](ASSET_MANIFEST.md) · [构建与验证](MAINTENANCE.md)

## 读者与范围 / Audience and scope

《多通道胶囊视觉检测软件 · 用户与技术指南》面向操作员、视觉工程师和设备维护人员。以现场需要回答的问题组织每一页。正文解释操作条件和结果，附录集中列出步骤与检查项。附录 A 直接生成四页速查，单独阅读时也要完整。

The guide serves operators, vision engineers and maintenance staff. Explain the conditions for an action, its expected result and how to verify it. Appendix A must also work as a stand-alone handout.

| 工作区 / Workspace | 收录重点 / Coverage |
| --- | --- |
| Inspect | 图像、通道、双视图、四次曝光、启停、组与批次。区分软件停止和设备停机。 |
| Recipe | 区分保存与应用。解释模型适用范围、标注、训练、面积过滤、长度、颜色及产品换型验证。标清哪些步骤在第三方工具中完成。 |
| Connections | 说明状态、报警、结果发送与工艺参数生效条件。说明通信确认的含义，实物剔除需单独核实。 |
| Records | 让读者能从批次定位到通道、曝光和报告。解释空位、NG 与技术异常。合格率、误检率与漏检率分别写清分母。 |
| Cameras | 解释成像质量、通道映射、ROI、参数和维护后的验证。与特定设备有关的维护动作以现场规程为准。 |

优先写已交付且可验证的功能。软件内部实现、试验性功能、完整寄存器表和特定设备的拆装流程留在各自的工程资料中。软件行为以对应版本的代码、配置约定、通信约定和界面为依据。对证据不完整的现象应保留适用条件。

## 双语与版式 / Language and layout

- 中英文按一个操作、一段说明或一张表对应。标题、前提、步骤、单位、图注与结论使用同一组事实。英文按读者习惯重写。
- 界面名称与当前软件一致。保留模型的实际标签，如 Spot、Break、Dent。首次出现可补充中文解释。
- 每个内容页保留稳定的 HTML ID。同一节可跨页，每页 ID 唯一。中英文共用配图和图号。目录、书签、页码与图号由构建过程生成。
- 采用 A4 纵向、白底、深蓝灰正文与青色辅助线。中文优先使用 Noto Sans CJK SC 或 Noto Sans SC。注意字号、对比度、中文换行、英文长词与表格末行。
- 步骤紧邻对应的界面或局部图。快速指南需保留操作前提和预期反馈。示意图、实拍和模拟数据在就近的图注或说明中标清。

Pair each instruction with its translation, including prerequisites, units, cautions and expected results. Keep one stable ID per content page. Both languages share numbered figures.

## 截图与证据 / Capture and evidence

主截图使用英文浅色界面，竖屏客户端 1080 × 1920，实际 DPR 1，保存为 PNG。以实际窗口和图片尺寸核对缩放。页面导览保留全貌，局部说明按原比例裁切。标记避开控件名称、掩膜、数值及工具原有标识。

同一案例的原图、测量、标记、阈值、最终结果与报告须能互相核对。新增素材逐项确认公开范围，优先使用独立演示数据或获准副本。检查客户信息、路径、账户、设备编号及网络配置。只提交实际引用且已审阅的素材。具体方法见[来源与替换步骤](ASSET_MANIFEST.md)。

Keep original image proportions and preserve the link between a photograph, its measurements and the reported outcome. Review any new public material before adding it to the [image index](assets/README.md).

## 界面术语 / UI terminology

| 中文 | English | 语义说明 |
| --- | --- | --- |
| 生产检测 | Inspect | 英文导航名称 |
| 配方 | Recipe | 保存的产品检测定义 |
| 连接 | Connections | 设备连接与通信 |
| 记录 | Records | 英文导航名称 |
| 相机 | Cameras | 英文导航名称 |
| 批号 | Batch ID | 生产批次，与 PLC 组不同 |
| 运行 | Run | 一次成功启动形成的检测会话 |
| 周期 | Cycle | 一次有效检测曝光的记录单位 |
| 组 | Group | 按配置归入同一组的一个或四个检测周期 |
| 通道 | Channel | 固定的设备检测位置 |
| 检测组数 | Inspection groups | 已完成并匹配 PLC 计数器的组数 |
| 检测位置数 | Positions inspected | 匹配组内的 OK + NG，排除空位 |
| 启动用户 | Started by | 每次启动时记录的用户 |
| 复核 | Review | 确认已复核批次检测汇总 |
| 面积过滤 | Area filter | 在 NG 页面复核因面积排除且最终为 OK 的位置 |
| 感兴趣区域 | Region of Interest (ROI) | 图像坐标内的通道区域 |
| 存在性检测 | Occupancy | 胶囊存在性/空位判断 |
| 长度 | Length | 当前软件的像素纵向长度测量 |
| 色相 | Hue (H) | HSV 色相分量 |
| 掩膜面积 | Mask Area | 模型返回的区域像素面积，单位为 px² |
| 误检 | False Positive | 需结合真实样本/参考标签判断 |
| 漏检 | False Negative | 需结合真实样本/参考标签判断 |
| 剔除请求 | Reject Request | 软件发出请求。实物剔除还需设备确认 |
| 图像存档 | Image Archive | 图像保存及历史关联 |
