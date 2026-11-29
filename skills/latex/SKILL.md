---
name: latex
description: 创建、编辑、排版和编译 LaTeX 论文、研究报告及投稿文稿。适用于用 LaTeX 写论文、搭建或拆分 .tex 项目、套用投稿模板、排版公式、插入图片或回归表、整理 BibTeX 文献引文、设置交叉引用、将 .tex 编译为 PDF，以及排查 XeLaTeX、latexmk 和参考文献报错。
---

# LaTeX

## LaTeX 项目结构

在项目根目录放置 `main.tex`、`preamble.tex`、`ref.bib` 和 `latexmkrc`。正文可以直接写在 `main.tex` 中。需要拆分章节时，先创建对应文件，再取消该行 `\input` 的注释。

```
.
├── main.tex                 # 论文入口
├── preamble.tex             # 字体、排版和宏包设置
├── ref.bib                  # BibTeX 文献库
├── latexmkrc                # XeLaTeX 编译配置
├── .gitignore               # 使用 Git 时复制 latex.gitignore
├── .vscode/                 # 使用 VS Code 时按需添加
│   └── settings.json        # 复制 vscode-settings.json
├── sections/                # 拆分正文时按需创建
│   └── 01_intro.tex         # 章节文件示例
├── figs/                    # 插图目录，按需创建
├── tabs/                    # 表格源码目录，按需创建
└── build/                   # 按编译指南运行命令后生成
```


> 此外，我们有针对性的模版，[AIdea-Labs](https://github.com/aidea-labs/paper-template) 和常见的中文经济学领域的[投稿模版](https://github.com/aidea-labs/econ-sbm-template)

## Resources

| 介绍 | 文件路径 | 描述 |
|---|---|---|
| 安装 LaTeX | [install_latex.py](./scripts/install_latex.py) | 检查现有环境，按系统安装 LaTeX 工具。 |
| 检查 LaTeX | [check_latex.py](./scripts/check_latex.py) | 试编译一份含中文、表格和参考文献的文档。 |
| 编译指南 | [latex-compile.md](./references/latex-compile.md) | 编译命令、PDF 输出位置和常见报错的处理方法。 |
| 论文入口 | [main.tex](./templates/main.tex) | 直接编写正文，也可按需启用已注释的章节引用。 |
| 导言区 | [preamble.tex](./templates/preamble.tex) | 配置字体、标题、数学、图表和交叉引用。 |
| 示例文献库 | [ref.bib](./templates/ref.bib) | 提供期刊论文、会议论文、预印本和 GitHub 项目的 BibTeX 条目。 |
| 编译配置 | [latexmkrc](./templates/latexmkrc) | 使用 XeLaTeX 编译，启用 SyncTeX 定位。 |
| VS Code 配置 | [vscode-settings.json](./templates/vscode-settings.json) | LaTeX Workshop 的编译、预览和清理设置。 |
| Git 忽略规则 | [latex.gitignore](./templates/latex.gitignore) | 忽略编译产物，保留插图和文献库。 |
| latexmk 配置说明 | [latexmkrc.md](./references/latexmkrc.md) | 查询编译引擎、输出目录和其他配置选项。 |
| 参考文献整理 | [how-to-organize-references.md](./references/how-to-organize-references.md) | 管理 BibTeX 条目、引用键和参考文献样式。 |
| 插入图片 | [guidance-on-inserting-figures.md](./references/guidance-on-inserting-figures.md) | 插入单图和组图，设置图注、尺寸和交叉引用。 |
| TikZ 绘图 | [tikz-in-latex.md](./references/tikz-in-latex.md) | 在 LaTeX 中绘制流程图。 |
| Python 出图 | [matplotlib-for-latex.md](./references/matplotlib-for-latex.md) | 使用 Matplotlib 导出适合论文排版的矢量图。 |
| Stata 图表 | [stata-for-latex.md](./references/stata-for-latex.md) | 用 Stata 导出描述性统计、回归表和图形。 |
| esttab 命令帮助 | [esttab-help.txt](./references/esttab-help.txt) | 查询 esttab 的选项和使用示例。 |
