# LaTeX 编译指南

## 安装和检查环境

在本技能目录运行以下命令，需要 Python 3.9 或更新版本。

```bash
python3 scripts/check_latex.py
python3 scripts/install_latex.py
```

第一条命令会在临时目录编译一份含中文、三线表和 BibTeX 引用的文档。检查完会清理临时文件。仅在需要安装时运行第二条命令。安装脚本会先检查现有环境，测试通过就跳过安装。

环境检查使用 TeX Live 自带的 Fandol 中文字体。本技能的[论文导言区](../templates/preamble.tex)另行指定了 Times New Roman 和 Songti SC。使用该模板前，请确认当前系统能找到这两种字体，或按项目要求在导言区指定可用的替代字体。

| 环境 | 安装方式 |
|---|---|
| macOS | 通过已安装的 Homebrew 安装 MacTeX 的命令行版本。 [Homebrew 安装说明](https://formulae.brew.sh/cask/mactex-no-gui) |
| Debian / Ubuntu | 通过 APT 安装 XeLaTeX、中文支持、latexmk 和文献工具。 [Ubuntu 软件包目录](https://packages.ubuntu.com/search?keywords=texlive) |
| 其他系统 | 用系统适用的方式安装 TeX Live，再运行检查脚本。 |

## 编译项目

进入含主 `.tex` 文件的目录。从主文件编译，例如 `main.tex`，它会加载导言区、章节和参考文献。已有项目优先沿用其编译引擎、`latexmkrc` 和入口文件。

项目已有 `latexmkrc` 时，让它决定编译引擎：

```bash
latexmk -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

没有 `latexmkrc` 且项目要求 XeLaTeX 时，显式指定引擎：

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

这两条命令会把 PDF 和日志分别写到 `build/main.pdf` 和 `build/main.log`。latexmk 会根据项目配置调用 BibTeX 或 Biber，并自动重复编译来更新引用和目录。遇到含 `% !TEX root` 的章节文件时，编译它指向的主文件。项目配置示例见 [latexmkrc 字段说明](./latexmkrc.md)。

## 常见错误

| 现象 | 怎么处理 |
|---|---|
| 终端找不到 `latexmk` 或 `xelatex` | 先运行检查脚本。MacTeX 已安装时，可在当前终端运行 `export PATH="/Library/TeX/texbin:$PATH"`，或重开终端。 |
| `File ... not found` | 从项目根目录编译，核对报错文件的路径和文件名。本技能的 [main.tex](../templates/main.tex) 默认注释了章节引用，可以直接写正文。需要拆分正文时，先创建对应的章节文件，再取消该行 `\input` 的注释。 |
| `The key 'ctex/section' is unknown` | 使用 `article` 加 `ctex` 宏包的项目，如果要通过 `\ctexset` 设置标题，可在首次加载时启用 `heading=true`。 |
| 找不到字体或出现 `Missing character` | 核对导言区指定的字体和编译引擎。模板指定的系统字体需要在当前机器可用。 |
| 编译结束后引用仍显示 `?` | 核对 `.bib` 路径、引用键、文献后端和对应日志。 [参考文献指南](./how-to-organize-references.md) |
| 出现 `Overfull \hbox` | 检查日志定位的行或 PDF 页面，确认是否为过宽的表格、公式或无法断行的内容。 |

最后打开 PDF，检查中文、图表、公式和引用。编译通过后仍需留意缺字和溢出提示。
