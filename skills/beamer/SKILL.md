---
name: beamer
description: 创建、修改、排版和编译 LaTeX Beamer 演示文稿。当用户提到 Beamer、LaTeX 幻灯片、LaTeX slides，或要求用 LaTeX 把论文、提纲或研究结果做成组会、学术报告、课程或答辩幻灯片时使用。也适用于调整现有 Beamer 的主题、封面、目录、页码、公式和图表，或将 Beamer .tex 源码编译为 PDF 及排查编译问题。
---

# Beamer

## 新建演示文稿

- 用户指定主题时，按指定主题制作。否则，复制 [示例项目](examples/research-talk/) 的 `main.tex`、`Ritsumeikan.sty`、`latexmkrc`、`ref.bib` 和 `pic/sample.pdf`。这是 UChicago Beamer 原版示例的中文翻译，沿用原版 4:3 主题、表格、公式、图形和参考文献。
- 在 `main.tex` 中填写标题、作者、机构和日期。短标题用于页脚。封面通过 `\titlepage` 生成，默认无 Logo。修改已有项目时，可删除封面中插入 Logo 的图片块及其专用间距。
- 用 `\section` 组织报告。原版主题会在每个章节及小节开头自动插入目录过渡页。安排页数时把这些过渡页和 Beamer 的分步显示算进去。
- 一页聚焦一个问题或结果。公式只保留讲解所需的部分。图表说明单位、基准和样本，模拟数据标明出处或用途。

## 编译与检查

在包含 `main.tex` 的目录运行：

```bash
latexmk -xelatex -outdir=build main.tex
```

PDF 输出为 `build/main.pdf`。中文示例用 `ctex` 和 TeX Live 的 Fandol 字体。编辑已有项目时沿用其编译器和设置。用仓库的 LaTeX 技能处理文献、插图和项目拆分。

检查编译日志里的报错、缺字和溢出。打开 PDF 检查封面、章节导航、公式、图表和实际页数，交付可编辑源码和 PDF。

## 模板来源

见 [acknowledge.md](acknowledge.md)。

## Resources

| 介绍 | 文件路径 | 描述 |
|---|---|---|
| 中文示例 | [main.tex](./examples/research-talk/main.tex) | 以原版示例为基础，展示封面、目录、分步显示、表格、公式和分栏。 |
| Beamer 主题 | [Ritsumeikan.sty](./examples/research-talk/Ritsumeikan.sty) | UChicago 原版主题，定义配色、章节导航和页脚。 |
| 编译配置 | [latexmkrc](./examples/research-talk/latexmkrc) | 设置 XeLaTeX 编译和 SyncTeX 定位。 |
| 参考文献 | [ref.bib](./examples/research-talk/ref.bib) | 原版示例使用的 BibTeX 文献库。 |
| 示例插图 | [sample.pdf](./examples/research-talk/pic/sample.pdf) | 图形与分栏页引用的原版插图。 |
| 模板致谢 | [acknowledge.md](./acknowledge.md) | 记录原模板、上游主题、许可和本地改动。 |
