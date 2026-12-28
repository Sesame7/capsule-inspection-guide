# 维护与导出 / Maintenance and export

[项目首页](README.md) · [v0.10 发布页](https://github.com/Sesame7/capsule-inspection-guide/releases/tag/v0.10) · [编辑规范](DOCUMENT_STANDARD.md) · [页码与 ID](DOCUMENT_OUTLINE.md) · [图像索引](assets/README.md)

**v0.10 · 2026-12-28 · 按需维护 / Maintained as needed**

本版以[检测软件 6cd84a2](https://github.com/Sesame7/capsule-vision-inspection/tree/6cd84a2c7c8d02263282e348cae6cfdf68969d1e)为基准。操作步骤、关键界面、统计定义、报告范围或现场验证结论有实质变化，或者发现错误时，修订相应内容。轻微外观变化可随下一次相关修订合并。无需定期重新发布。

For the original edition, use the tagged source tree or the [complete source archive](https://github.com/Sesame7/capsule-inspection-guide/releases/download/v0.10/capsule-inspection-guide-v0.10-source.zip). Both contain every image and case label required to build the guide. Update the affected pages when instructions, screens, reporting rules or verified examples change.

## 1. 定位改动 / Locate a change

- 先从[页码索引](DOCUMENT_OUTLINE.md)找到对应 HTML 和稳定 ID。保留原有 ID，以便标题变化后仍能跳转到同一主题。
- 按需核对软件的[架构](https://github.com/Sesame7/capsule-vision-inspection/blob/6cd84a2c7c8d02263282e348cae6cfdf68969d1e/docs/architecture.md)、[配置](https://github.com/Sesame7/capsule-vision-inspection/blob/6cd84a2c7c8d02263282e348cae6cfdf68969d1e/docs/configuration.md)、[通信](https://github.com/Sesame7/capsule-vision-inspection/blob/6cd84a2c7c8d02263282e348cae6cfdf68969d1e/docs/communication.md)、[术语](https://github.com/Sesame7/capsule-vision-inspection/blob/6cd84a2c7c8d02263282e348cae6cfdf68969d1e/docs/terminology.md)和实际界面。修订新版时指向相应的软件版本。
- 同步修订中文、英文、图注、术语表和相关附录。查询[配图的全部引用页](assets/README.md)，仅替换受影响的素材。复核新图后再更新[文件校验值](assets/manifest.json)。

| 源文件 / Source | 作用 / Role |
| --- | --- |
| [chapters/](chapters/) · [appendices/](appendices/) | 六章正文及附录 A–F。第 3 章的 [§3.4](chapters/03-4-model-training.html) 构建时插入 §3.3 与 §3.5 之间。速查版复用[附录 A](appendices/A-quick-production.html)。 |
| [front.html](front.html) · [guide.css](styles/guide.css) · [book.css](styles/book.css) | 封面、两页目录、A4 版式、页眉页脚、书签及屏幕样式。 |
| [assets/](assets/) · [案例值](assets/cases/case-values.json) | 38 张演示图、44 张案例图和第 51 页的两项测量标签。详见[来源说明](ASSET_MANIFEST.md)。 |
| [build_guide.py](build_guide.py) | 按 `PARTS` 排序，生成图号、目录和导航，内嵌配图，检查 PDF 页数和命名目标，写出索引。 |

每个 `section.page` 对应一页。保留标题、英文副标题和节号。增删章节时核对 `PARTS`、封面目录、页码索引及源包文件清单。

## 2. 从干净副本构建 / Build from a clean checkout

复现初版时，从 `v0.10` 标签或原始源包根目录执行。需要带署名和许可的版本时，使用当前主分支或许可补充包中的源码。只需手册工程和排版环境。已验证的环境为 Windows、Python 3.12、WeasyPrint 68.0、pypdf 7.4.2、Pango 1.56.4 和 Noto Sans SC。字体也可使用 Noto Sans CJK SC。不同字体或运行库可能改变换行，需重新检查版面。

Use a separate Python 3.12 environment. Install Pango and a Simplified Chinese font (Noto Sans SC or Noto Sans CJK SC) before rendering. On Windows, set `WEASYPRINT_DLL_DIRECTORIES` in the current shell if Pango is outside the DLL search path. Check Fontconfig if Chinese text appears as boxes.

```powershell
uv venv --python 3.12 .venv
$python = ".\.venv\Scripts\python.exe"
uv pip install --python $python -r requirements.txt
& $python -m weasyprint --info
& $python build_guide.py --html --output "output/capsule-inspection-guide-v0.10.pdf"
& $python build_guide.py --quick --html --output "output/quick-production-v0.10.pdf"
```

若使用自带的 Pango DLL 目录，只需在当前终端设置 `WEASYPRINT_DLL_DIRECTORIES`。自定义 Fontconfig 时检查 `FONTCONFIG_FILE` 和 `FONTCONFIG_PATH`。排版不依赖检测程序、现场数据库、训练工具或相机。

每条构建命令输出 PDF、离线 HTML 和 `.index.json`。省略 `--html` 可只输出 PDF 与索引。索引列出版本、章节起始页、图数和每页的中英文标题与 ID。HTML 可直接用浏览器打开，打印以发布的 PDF 为准。

Each build writes a PDF and page index. With `--html`, it also writes a single offline HTML file with embedded images. The quick guide has its own page numbers.

## 3. 复核成品 / Validate the edition

| v0.10 基线 | 完整版 / Full | 速查版 / Quick |
| --- | ---: | ---: |
| A4 页 / Pages | 98 | 4 |
| 双语图注 / Figures | 125 | 8 |
| 书签 / Bookmarks | 109 | 5 |
| 内容页 / Content pages | 95 | 4 |

1. 检查构建结果和逐页索引。脚本会在缺图、校验值不符、重复 ID、链接断开、页数异常或命名目标错位时报错。先解决源文件和字体问题，再核对预期页码。
2. 渲染 PDF，检查中文字体、双语标题、图注、表格末行及裁切。试用两页目录、正文与附录的返回链接。对照完整版第 74–77 页和独立速查第 1–4 页。
3. 用[演示批次](ASSET_MANIFEST.md)复核第 16、52–55 页和速查的统计。第 51 页的历史图与测量值应保持配对。
4. 检查 README 的链接、相对路径、锚点和下载文件名。涉及封面或样张内容时同步更新 [previews/](previews/) 和首页文字。下列命令使用 Poppler 从本版 PDF 输出三个样张。

```powershell
$pdf = "output/capsule-inspection-guide-v0.10.pdf"
pdftoppm -f 27 -l 27 -singlefile -scale-to 1680 -png $pdf previews/annotation
pdftoppm -f 52 -l 52 -singlefile -scale-to 1680 -png $pdf previews/review
pdftoppm -f 54 -l 54 -singlefile -scale-to 1680 -png $pdf previews/report
```

## 4. 归档与发布 / Package and publish

发布新版本时同步更新构建脚本中的 `EDITION_DATE` 和 `VERSION`、首页横幅、版本号、相关页码与链接。用匹配的干净副本生成源包。以下命令采用 v0.10 文件名，示例中的 `$python` 沿用第 2 节。

```powershell
& $python build_guide.py --html --output "output/capsule-inspection-guide-v0.10.pdf" --source-zip "output/capsule-inspection-guide-v0.10-source.zip"
```

构建脚本用版本日期固定默认字体时间戳和源包内的文件时间。若已设置 `SOURCE_DATE_EPOCH`，字体工具沿用该值。核对下载文件时使用 Release 的 SHA-256 清单。自行重建时，字体、依赖或系统差异仍可能改变结果。

从当前主分支构建时，源包还会收录 [CC BY 4.0](LICENSE)、[MIT](LICENSE-MIT) 和[素材范围说明](NOTICE.md)。分发离线 ZIP 时一并收录这三份文件。复核封面、附录 A 末页和独立速查末页的署名、许可链接与图像排除说明。替换配图时同步检查来源与使用权限。

Builds from the current branch or the source in the license supplement include both license texts and `NOTICE.md` in the source archive. Include the same files in the offline ZIP and check the credit and links on the cover and at the end of both copies of Appendix A.

源包包含列明的编辑源、预览、配图、案例值、`edition.index.json` 和包内 `SHA256SUMS.txt`。已有 ZIP 会保留，请为新归档选用新文件名。默认从仓库读取案例。如需交叉验证，`--cases` 可指定案例目录或相同版本的完整源包。

将两份 PDF、含两份 HTML 和对应索引的离线 ZIP、完整源包及四个文件的 SHA-256 清单附在相同标签的 GitHub Release 下。下载附件验证校验值，从解压后的源包重建两份手册。保留旧标签及对应成品，便于按原版本回查。

Publish the two PDFs, offline ZIP, source ZIP and checksums together. Verify the downloaded files and rebuild from an extracted copy. Keep earlier releases available for their matching software revisions.
