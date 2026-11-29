# 在 LaTeX 中插入图片
## 基本操作
插入图片前先在导言区引入 `graphicx` 宏包。图片统一放在 figs 目录的话，把搜索路径也一起配上，后面引用只写文件名就行。

```latex
\usepackage{graphicx}
\graphicspath{{figs/}}
```

不想配搜索路径的话，把 `figs/` 写进文件名里也一样。

最简单的插入就是一行 `\includegraphics`，把图片文件名放进去。

```latex
\includegraphics{01_overview.pdf}
```

这一行会按图片的原始尺寸把它塞进当前位置，跟正文文字排在一起。想让图片单独成块、可以浮动，就套一个 figure 环境。

```latex
\begin{figure}[htbp]
    \centering
    \includegraphics{01_overview.pdf}
\end{figure}
```

`[htbp]` 是给 LaTeX 的浮动位置建议，`\centering` 让图片在版心内居中。浮动位置的具体控制会在[尺寸与位置调整](#尺寸与位置调整)一节展开讲。扩展名可以省略，但建议写全，避免同名文件存在时选错。

## 拼图

多张图拼成一张，用 `subcaption` 宏包。每张子图放进 `subfigure` 环境，可以各自带编号、标题和 label，外层套一个 `figure` 给整组图加标题。

```latex
\usepackage{subcaption}
```

左右两张并排

```latex
\begin{figure}[htbp]
    \centering
    \begin{subfigure}{0.48\textwidth}
        \centering
        \includegraphics[width=\linewidth]{01_overview.pdf}
        \caption{全样本}
        \label{fig:overview-all}
    \end{subfigure}
    \hfill
    \begin{subfigure}{0.48\textwidth}
        \centering
        \includegraphics[width=\linewidth]{02_trend.png}
        \caption{分样本}
        \label{fig:trend-split}
    \end{subfigure}
    \caption{描述性统计}
    \label{fig:descriptive}
\end{figure}
```

要点

- 两个子图宽度加起来要小于 `\textwidth`，0.48 加 0.48 刚好，中间用 `\hfill` 顶开
- 子图里的图片用 `width=\linewidth` 撑满子图，两张图大小自然一致
- 外层 `\caption` 给整组图编号，`\ref{fig:descriptive}` 引用整张图，`\ref{fig:overview-all}` 引用子图
- 只想要子图编号里的字母，用 `\subref{fig:overview-all}`

纵向堆叠就让每个子图宽度接近 `\textwidth`，一行一个。2x2 网格用四个 0.48 宽的 subfigure，两个一行，行与行之间空一行。

图片高度不一致时，给 subfigure 加上 `[b]`，写成 `\begin{subfigure}[b]{0.48\textwidth}`，让几张图底部对齐。

`subcaption` 和老宏包 `subfig`、`subfigure` 冲突，三者只用一个。

## 图题与交叉引用

### 加图题

`\caption` 生成图题和编号，`\label` 给图起引用名。两者顺序不能反，`\label` 必须写在 `\caption` 后面，写在前面的话，`\ref` 拿到的会是章节号，图的编号对不上。

```latex
\begin{figure}[htbp]
    \centering
    \includegraphics{01_overview.pdf}
    \caption{样本期内各变量的变化趋势}
    \label{fig:overview}
\end{figure}
```

正文里引用写「图~\ref{fig:overview}」，波浪号是不换行空格，防止「图」和编号被拆到两行。英文稿写 `Figure~\ref{fig:overview}`。

label 统一用 `fig:` 前缀，子图用能看出从属关系的名字，如 `fig:descriptive-sample`。

### 加图注

图的数据来源、说明这类文字放在 `\caption` 后面，包在一个和图片同宽的 minipage 里，字号调小。

```latex
\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.8\textwidth]{01_overview.pdf}
    \caption{样本期内各变量的变化趋势}
    \label{fig:overview}
    \begin{minipage}{0.8\textwidth}
        \footnotesize
        数据来源为 CFPS 2020，纵轴为均值。
    \end{minipage}
\end{figure}
```

不要用 `\footnote` 加图注，浮动体里的脚注不会正常落到页脚。

### 不编号的图题

补充材料里需要不参与编号的标题，加载 `caption` 宏包后用 `\caption*`。

```latex
\usepackage{caption}
...
\caption*{补充图，稳健性检验}
```

### 自动引用

图多的时候可以用 cleveref，`\cref` 会自动补上「图」字，多个 label 用逗号隔开还会自动排序。cleveref 要在 hyperref 后面加载。

```latex
\usepackage{cleveref}
...
\cref{fig:overview,fig:descriptive}
```

中文名称不对的话，用 `\crefname{figure}{图}{图}` 改。

## 尺寸与位置调整

### 尺寸

`\includegraphics` 的常用选项

| 选项 | 作用 |
| --- | --- |
| `width=0.8\textwidth` | 按版心宽度的比例设定宽度，最常用 |
| `height=5cm` | 按高度缩放，比例自动保持 |
| `keepaspectratio` | 同时写宽和高时，强制保持原图比例 |
| `scale=0.5` | 整体缩放，不如按宽度设定稳 |
| `angle=90` | 旋转角度 |

```latex
\includegraphics[width=0.8\textwidth]{01_overview.pdf}
\includegraphics[width=0.8\textwidth,height=5cm,keepaspectratio]{01_overview.pdf}
\includegraphics[angle=90,width=0.8\textwidth]{01_overview.pdf}
```

宽度优先用 `\textwidth` 的比例，别写死多少 cm，换页面设置的时候图不会溢出。双栏排版里用 `\columnwidth`，在 minipage 和 subfigure 里用 `\linewidth`。

LaTeX 里没有 px，常用单位是 cm、in、pt、em。

### 位置

figure 是浮动体，`figure` 后面的中括号里写的是一组位置偏好，字母含义如下。

| 字母 | 含义 |
| --- | --- |
| `h` | here，尽量放在当前位置 |
| `t` | top，放到页顶 |
| `b` | bottom，放到页底 |
| `p` | page，单独放到浮动页 |
| `!` | 放宽限制，允许更多浮动体 |
| `H` | 绝对钉在当前位置，需要 float 宏包 |

`[htbp]` 的意思是按 here、top、bottom、page 的顺序依次尝试，都放不下就往后挪。所以图经常会跑到下一页甚至更后面，这不是编译错误。

想钉死位置就加载 float 宏包，用 `[H]`。

```latex
\usepackage{float}
...
\begin{figure}[H]
```

`[H]` 用多了页面里会留大片空白，不着急的时候还是用 `[htbp]`。

只想限制浮动不跨过某个点，用 placeins 宏包的 `\FloatBarrier`。

```latex
\usepackage{placeins}
...
\FloatBarrier
```

## TikZ 插入流程图
[@tikz-in-latex.md](tikz-in-latex.md)

## 用 Stata 和 Python 生成图片（建议用法）
[@stata-for-latex.md](stata-for-latex.md#画图)
[@matplotlib-for-latex.md](matplotlib-for-latex.md)

## 注意事项
- 生成图优先用矢量格式。模板走 xelatex，直接导出 pdf，折线图和散点图不要用 jpg。png 留给截图这类位图，分辨率至少 300 dpi
- 文件名只用英文、数字、下划线和连字符，不要出现中文和空格。figs/ 下沿用 `01_overview` 这种编号加英文描述
- 文件名大小写要和引用保持一致，Overleaf 上区分大小写
- label 统一用 `fig:xxx`，写在 `\caption` 后面，不要重复使用同一个 label
- 图内不要自带标题，标题交给 `\caption`。图片里的字号要和正文字号接近
- 双栏文档里图宽用 `\columnwidth`，要横跨两栏就把 `figure` 换成 `figure*`
- 图宽超过版心时编译会报 `Overfull \hbox` 警告，检查 `width` 设置
- 找不到图片文件时，依次检查路径、扩展名和 `\graphicspath` 的斜杠，路径末尾必须带斜杠
- 同一张图不要同时放 pdf 和 png 两个版本，文件名写一半时容易选错版本
