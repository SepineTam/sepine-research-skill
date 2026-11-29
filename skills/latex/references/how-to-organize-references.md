# 如何整理参考文献

## 1. bib 文件怎么放

### 文件系统

项目里只放一个 `ref.bib`（或其他 bib 文件），所有条目集中管理。条目多了按主题拆，统一放在 `refs/` 目录下，文件名用主题命名，如 `refs/labor.bib`、`refs/gender.bib`。natbib 在 `\bibliography{refs/labor,refs/gender}` 里用逗号分隔多个文件，biblatex 每个文件写一条 `\addbibresource{refs/labor.bib}`。同一条目只放在一个文件里。

`.bib` 是纯文本，用 UTF-8 保存。

### 在 tex 文件中

natbib 的写法

```latex
\usepackage{natbib}
...
\bibliographystyle{plainnat}
\bibliography{ref}
```

biblatex 的写法

```latex
\usepackage[style=authoryear,backend=biber]{biblatex}
\addbibresource{ref.bib}
...
\printbibliography
```

`\bibliography` 里的 `ref` 不带扩展名，`\addbibresource` 要写全 `ref.bib`。

## 2. 条目怎么写

### 常规类型

| 类型 | 用途 | 必填字段 |
| --- | --- | --- |
| `@article` | 期刊论文 | author, title, journal, year |
| `@book` | 专著 | author 或 editor, title, publisher, year |
| `@incollection` | 文集中的一章 | author, title, booktitle, publisher, year |
| `@techreport` | 工作论文、机构报告 | author, title, institution, year |
| `@unpublished` | 未发表手稿 | author, title, note |
| `@phdthesis` | 博士论文 | author, title, school, year |
| `@misc` | 网页、数据、其他 | author 或 title, year, url |

### 特殊来源

| 来源 | 用什么类型 | 关键字段 |
| --- | --- | --- |
| NBER 工作论文 | `@techreport` | institution 写 National Bureau of Economic Research，type 写 Working Paper，number 写编号 |
| arXiv 论文 | `@article` 或 `@misc` | journal 写 arXiv preprint arXiv:编号，biblatex 也可以用 eprint 字段 |
| Google Scholar 导出 | `@article` 或 `@inproceedings` | 一般缺 doi 和页码，用之前补齐 |
| GitHub 项目 | `@misc`，biblatex 可用 `@software` | howpublished 或 url 放仓库地址，note 标 GitHub repository |

### 例子

[@../templates/ref.bib](../templates/ref.bib)

作者列表再长也要完整保留，从 Zotero 导出后原样放进 `author` 字段，不要删名字，也不要在条目里写 et al. 或 and others，文末怎么显示是样式的事，交给 bst 或 biblatex 处理。机构作者用双层花括号包住，避免被样式拆成个人名，如 `{{DeepSeek-AI}}`。

## 3. 引用键怎么起名

默认用 author 加 year 加关键词，全小写，看到 key 就能想起是哪篇。

- `goldin2014grand`
- `becker1965theory`

有些文献在领域里有约定俗成的短名，这种直接用短名，不用套默认规则。

- Attention Is All You Need 用 `transformer`
- DeepSeek R1 用 `r1`
- GitHub 项目直接用仓库名，如 `stata-mcp`

判断标准是短、好记、领域里一眼认得出指哪篇。没有这种记号时就老实按 authoryearkeyword 来，不要硬造。

key 在一次编译里必须唯一，重复了 bibtex 会报错。从 Zotero 导出的条目在 Better BibTeX 里锁定 key，之后改标题也不会变。

## 4. 正文怎么引用

natbib

```latex
\citet{goldin2014grand}                 % Goldin (2014)
\citep{goldin2014grand}                 % (Goldin, 2014)
\citep[see][p.~10]{goldin2014grand}     % (see Goldin, 2014, p. 10)
```

biblatex

```latex
\textcite{goldin2014grand}              % Goldin (2014)
\parencite{goldin2014grand}             % (Goldin, 2014)
```

`\citet` 把作者嵌进句子里，`\citep` 把整个引用放括号里。中文写作里常见的「Goldin（2014）发现」，对应的就是 `\citet` 的编译效果。

natbib 和 biblatex 二选一，不要混用。

## 5. 参考文献样式

natbib 用 `\bibliographystyle{...}` 选样式，常见的有 `plainnat`、`apalike`，期刊模板会自带专属 bst。

biblatex 在加载宏包时用 `style=authoryear` 这类选项，样式文件由宏包管理。

样式决定作者年份格式、排序和缩写，换期刊只换样式，条目不用动。

## 6. 借助工具整理

### AIdea-Zotero-MCP

先检查当前环境里有没有 AIdea-Zotero-MCP 提供的工具，有就直接用它检索文献、导出 bib 条目。

没有的话建议安装，仓库地址 https://github.com/aidea-labs/aidea-zotero-mcp 。也可以使用现成的 [zotero skill](https://github.com/SepineTam/sepine-research-skill/blob/main/skills/zotero/SKILL.md)。

### Zotero 和 Better BibTeX

- 在 Zotero 里装 Better BibTeX 插件
- 右键文献选导出，格式选 Better BibTeX
- 导出时勾选 Keep updated，Zotero 里改了条目，bib 文件自动跟着更新
- 在插件设置里固定引用键格式，锁定之后 key 不会随标题变化

### Google Scholar

每条记录点引用，选 BibTeX 导出。结果经常缺 doi 和页码，用之前核对一遍。

## 7. 常见坑

- 字段里的 `&`、`%`、`#`、`_` 要转义成 `\&`、`\%`、`\#`、`\_`
- 标题里的专有名词大写用花括号保护，如 `{COVID-19}`、`{LLMs}`，否则部分样式会改成小写
- 页码区间用两个连字符，如 `1091--1119`
- 没被正文引用的条目不会出现在文末，想全部列出来用 `\nocite{*}`
- 同一篇文献的 arXiv 版和正式发表版不要同时收录，正式发表后优先引正式版
- 作者列表必须完整，从 Zotero 原样导出全部姓名，不要删减，也不要在条目里手写 et al.，机构作者用 `{{名字}}` 包住
- 中文文献要用 xelatex 编译，条目保持 UTF-8，样式选支持中文的，如 gbt7714
- 改了 key 要同步改正文里的 `\cite`，否则引用处会变成问号
