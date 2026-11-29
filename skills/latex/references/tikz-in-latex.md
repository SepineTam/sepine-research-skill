# 在 LaTeX 中用 TikZ 画流程图

## 1. TikZ 是什么

TikZ 是 LaTeX 的绘图宏包，直接用代码在文档里画矢量图。线条、方框、箭头都是矢量，放大不会糊，字体和正文一致。TeX 发行版自带，不需要额外安装。

它适合画流程图、机制图、框架图这类结构示意图。数据图不要用它画，折线图和散点图交给 Stata 或 Python 导出 pdf，再按插入图片那一篇的方法放进论文。

## 2. 最小可运行例子

导言区加载 tikz 宏包，正文里用 tikzpicture 环境。

```latex
\documentclass{article}
\usepackage{tikz}

\begin{document}

\begin{tikzpicture}
    \draw (0,0) rectangle (3,1);
    \node at (1.5,0.5) {Hello};
\end{tikzpicture}

\end{document}
```

`\draw` 画图形，`\node` 放文字。这段编译出来就是一个矩形，中间写着 Hello。

## 3. 坐标与基本图形

坐标写成 `(x,y)`，默认单位是厘米。

```latex
\draw (0,0) -- (2,0);                 % 线段
\draw[->] (0,0) -- (2,0);             % 带箭头
\draw[thick, dashed] (0,0) -- (2,0);  % 加粗虚线
\draw (0,0) rectangle (2,1);          % 矩形
\draw (0,0) circle (0.5);             % 圆
```

`++` 表示相对于上一个点的坐标。

```latex
\draw (0,0) -- ++(1,0) -- ++(0,1);
```

这条路径先向右 1 厘米，再向上 1 厘米。

常用样式选项

| 选项 | 作用 |
| --- | --- |
| `->` | 末端加箭头 |
| `thick` | 加粗 |
| `dashed` | 虚线 |
| `red`、`blue` | 颜色 |

## 4. 节点和文字

节点用 `\node`，`at` 指定位置，括号里给节点起名，后面连线直接用这个名字。

```latex
\begin{tikzpicture}
    \node[draw] (start) at (0,0) {开始};
    \node[draw, rounded corners] (process) at (0,-1.5) {处理数据};
    \draw[->] (start) -- (process);
\end{tikzpicture}
```

- `draw` 给节点加边框
- `rounded corners` 变圆角
- `above`、`below`、`left`、`right` 控制文字在坐标的哪一侧
- `align=center` 配 `text width` 可以写多行，换行用 `\\`

```latex
\node[draw, align=center, text width=3cm] {第一行\\第二行};
```

## 5. 画一个完整的流程图

先加载三个库，positioning 提供相对定位，arrows.meta 提供箭头样式，shapes.geometric 提供菱形。

```latex
\usetikzlibrary{positioning, arrows.meta, shapes.geometric}
```

一个包含判断分支的完整例子

```latex
\begin{figure}[htbp]
    \centering
    \begin{tikzpicture}[
        node distance=1.2cm,
        box/.style={draw, rounded corners, minimum width=3cm, minimum height=1cm, align=center},
        decision/.style={draw, diamond, aspect=2, minimum width=3cm, align=center},
        arrow/.style={-{Stealth}}
    ]
        \node[box] (start) {开始};
        \node[box, below=of start] (data) {数据清洗};
        \node[decision, below=of data] (check) {样本完整？};
        \node[box, below=of check] (est) {基准回归};
        \node[box, below=of est] (end) {结束};

        \draw[arrow] (start) -- (data);
        \draw[arrow] (data) -- (check);
        \draw[arrow] (check) -- node[right] {是} (est);
        \draw[arrow] (check.east) -- ++(1.5,0) node[right] {否} |- (data.east);
        \draw[arrow] (est) -- (end);
    \end{tikzpicture}
    \caption{数据处理流程}
    \label{fig:flow}
\end{figure}
```

几个要点

- `below=of start` 表示放在 start 正下方，距离由 `node distance` 控制
- 节点命名之后，`(start) -- (data)` 会自动从边框连到边框
- `|-` 表示先竖后横的折线，`-|` 是先横后竖
- `check.east` 是菱形右边的锚点，north、south、east、west 和四个角都能用
- `-{Stealth}` 是箭头样式，定义一次，全图复用

## 6. 样式复用

把重复的样式写进 `\tikzset`，放导言区或 tikzpicture 的选项里都行。

```latex
\tikzset{
    box/.style={draw, rounded corners, minimum width=3cm, minimum height=1cm, align=center},
    decision/.style={draw, diamond, aspect=2, minimum width=3cm, align=center},
    arrow/.style={-{Stealth}}
}
```

之后写 `\node[box]` 就行，不用每次都重复一堆选项。

缩放整个图用 `scale`，注意它只缩坐标和图形，节点里的文字大小不变。

```latex
\begin{tikzpicture}[scale=0.8]
...
\end{tikzpicture}
```

文字也要跟着缩，加上 `transform shape`。

```latex
\begin{tikzpicture}[scale=0.8, transform shape]
...
\end{tikzpicture}
```

## 7. 放进论文

小图直接写在 `figure` 环境里，caption 和 label 的写法和普通插图一样，第 5 节已经给过完整例子。

图很复杂、编译明显变慢时，把图单独做成一个文件，用 standalone 文档类。

```latex
\documentclass[tikz, border=2pt]{standalone}
\begin{document}
\begin{tikzpicture}
    ...
\end{tikzpicture}
\end{document}
```

编译出来的 pdf 放到 figs 目录，正文里用 `\includegraphics` 引入，和普通图片没有区别。改图的时候只编译这个独立文件，主文档不动。

## 8. 常见坑

- 节点里写中文要用 xelatex 编译，pdflatex 会报错或者乱码
- 忘了 `\usetikzlibrary` 会报 unknown key，菱形要 shapes.geometric，相对定位要 positioning，箭头样式要 arrows.meta
- 节点重叠通常是坐标写死了，改用 positioning 的 `below=of`、`right=of`
- `scale` 不改文字大小，要一起缩放就加 `transform shape`
- 图太宽超出页面时先调 `scale`，还不行再考虑拆图，不要用 `\resizebox` 硬压，字号会乱
- 复杂 TikZ 图编译慢，抽成 standalone 单独编译
