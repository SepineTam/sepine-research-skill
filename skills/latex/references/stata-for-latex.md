# 使用 Stata 输出图表指南

## 输出回归表

### 描述性统计

用 `estpost summarize` 收集统计量，再用 `esttab` 写成 tex 文件。先把变量 label 设好，`label` 选项会直接拿来当行名。

```stata
* 描述性统计，输出到 tabs/01_descriptive.tex
estpost summarize lnwage educ exper female, detail

esttab using "tabs/01_descriptive.tex", replace ///
    cells("count(fmt(%9.0fc)) mean(fmt(3)) sd(fmt(3)) min(fmt(3)) max(fmt(3))") ///
    noobs nonumbers nomtitles ///
    booktabs ///
    label
```

`cells()` 决定列的顺序和格式，上面依次是样本量、均值、标准差、最小值、最大值。`noobs` 去掉表底重复的样本量，`nonumbers` 和 `nomtitles` 去掉表头的模型编号和标题。

LaTeX 这边和回归表一样，外层自己搭 table 环境。

```latex
\begin{table}[htbp]
    \centering
    \input{tabs/01_descriptive.tex}
    \caption{描述性统计}
    \label{tab:descriptive}
\end{table}
```

导言区记得加载 `\usepackage{booktabs}`。

### esttab 输出回归表

`esttab` 是 estout 宏包里的命令，把 Stata 的回归结果直接写成 LaTeX 表格。流程分两步，先用 `eststo` 把每个模型存下来，再用一个 `esttab` 把存下的模型并排输出。

没装的话先装

```stata
ssc install estout
```

一个三列的例子，控制变量逐步加入

```stata
eststo m1: reg lnwage educ, robust
eststo m2: reg lnwage educ exper, robust
eststo m3: reg lnwage educ exper female, robust

esttab m1 m2 m3 using "tabs/02_baseline.tex", replace ///
    b(3) se(3) ///
    star(* 0.1 ** 0.05 *** 0.01) ///
    booktabs ///
    label ///
    mtitles("模型 1" "模型 2" "模型 3") ///
    stats(N r2, labels("样本量" "R2") fmt(%9.0fc %9.3f)) ///
    keep(educ exper female)
```

常用选项

| 选项 | 作用 |
| --- | --- |
| `b(3)` | 系数保留三位小数 |
| `se(3)` | 括号里放标准误，保留三位 |
| `t(3)` | 括号里改用 t 值 |
| `star(...)` | 显著性星号的水平 |
| `booktabs` | 输出三线表，配合 LaTeX 的 booktabs 宏包 |
| `label` | 行名用变量的 label，没有 label 就显示变量名 |
| `mtitles(...)` | 每一列的标题 |
| `stats(...)` | 表底加样本量、R2 这类统计量 |
| `keep(...)`、`drop(...)` | 控制显示哪些系数 |
| `replace` | 允许覆盖已有文件 |

每个选项的详细说明见 [esttab-help.txt](./esttab-help.txt)。

LaTeX 这边把生成的 tex 文件当一个表格片段引入

```latex
\begin{table}[htbp]
    \centering
    \input{tabs/02_baseline.tex}
    \caption{基准回归结果}
    \label{tab:baseline}
\end{table}
```

表题和 label 统一在 LaTeX 里写，esttab 只负责生成表格主体，这样编号和引用都在自己手里。

需要加表注就用 `addnotes("括号内为稳健标准误")`，会跟在表格底部。

## 画图

### twoway 基本用法

`twoway` 是 Stata 画图的主命令，散点、折线、拟合线都是它的子命令。多个图层用括号叠起来，一个括号一层。

```stata
twoway (scatter lnwage educ) (lfit lnwage educ), ///
    xtitle("Years of schooling") ///
    ytitle("Log wage") ///
    legend(order(1 "Sample" 2 "Linear fit"))
```

- `scatter` 画散点，`lfit` 画线性拟合线，`line` 和 `connected` 画折线
- `xtitle()` 和 `ytitle()` 设置坐标轴标题
- `legend(order(...))` 按图层编号给图例改名
- 分组比较用 `by()`，比如 `by(female, rows(1))` 按性别左右各画一张

### 导出成 pdf

图画好之后用 `graph export` 导出，文件名遵守 figs 目录的编号规则。

```stata
graph export "figs/01_overview.pdf", replace
```

png 只用在预览或者投稿系统强制要求的场合，导出时把宽度调大。

```stata
graph export "figs/01_overview.png", width(2000) replace
```

图里不要加标题，标题交给 LaTeX 的 caption。嵌回论文的写法见[插入图片指南](./guidance-on-inserting-figures.md)。

## 常见坑

- `esttab` 没装会报 command not found，先 `ssc install estout`
- 表格超出版心，LaTeX 侧调 `\small` 或者列宽
- booktabs 表格需要在导言区加载 `booktabs` 宏包
- `esttab` 的输出目录不存在会报错，先建好 `tabs/` 和 `figs/`
- 图导出成 png 会糊，论文用 pdf
- 图里用中文标签可能显示成方块，换字体或者改用英文标签
- Stata 的工作目录不对，导出的文件找不到
