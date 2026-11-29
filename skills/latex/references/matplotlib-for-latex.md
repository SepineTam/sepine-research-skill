# 使用 matplotlib 出适合 LaTeX 的矢量图

## 1. 基本要求

- 一律存 pdf，矢量图放大不失真
- 图宽按最终排版宽度定，插进论文时尽量不缩放
- 字号和字体向正文看齐，缩放会改变字号的最终大小
- 图里不要放标题，标题交给 LaTeX 的 caption
- 去掉多余边框、网格和图例框，保持干净

## 2. 最小例子

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [2.1, 3.4, 3.9, 5.2]

fig, ax = plt.subplots(figsize=(5.2, 3.5), constrained_layout=True)
ax.plot(x, y, marker="o")

fig.savefig("figs/01_overview.pdf", bbox_inches="tight", pad_inches=0.02)
```

- `figsize` 单位是英寸，5.2 乘 3.5 对应 6.5 英寸版心的 0.8 倍宽
- `constrained_layout=True` 自动处理标签和图例的重叠
- `bbox_inches="tight"` 裁掉多余白边
- 存成 pdf 就是矢量图

## 3. 尺寸和字号

先确定图在论文里占多宽，再反推 figsize。

- 版心 6.5 英寸，插图用 `width=0.8\textwidth`，figsize 宽度就设 5.2 英寸
- 双栏论文的栏宽大约 3.2 英寸，单栏图按这个宽度出
- 字号按最终尺寸设，常见的正文 12pt 配图内 10pt 到 11pt

figsize 和插入宽度对不上时，LaTeX 会缩放图片，图里的字也跟着缩。出图时就把宽度设对，保持 1 比 1，字号才是你设定的那个大小。

## 4. 常用设置

```python
plt.rcParams.update({
    "font.size": 10,
    "font.family": "serif",
    "font.serif": ["Times New Roman", "STIXGeneral", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.8,
    "lines.linewidth": 1.2,
    "legend.frameon": False,
})
```

- `font.serif` 按顺序找字体，找不到就往后排
- `mathtext.fontset` 用 stix，和图里的 Times 系字体搭配
- 去掉上右边框是经济学论文的常见风格
- `legend.frameon` 关掉图例边框

想要图和正文完全同款字体，可以开 LaTeX 渲染。

```python
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
})
```

代价是每次出图都调一次 LaTeX，速度慢一些，中文标签也不适合走这条路。

## 5. 中文标签

中文图需要指定一个带中文字形的字体。

```python
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["PingFang SC", "Heiti SC", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False
```

`axes.unicode_minus` 设成 False，负号才不会显示成方块。LaTeX 那边要用 xelatex 配 ctex 编译。

## 6. 导出

```python
fig.savefig("figs/01_overview.pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig("figs/01_overview.png", dpi=300, bbox_inches="tight")
```

- 论文用 pdf，png 只用于预览或者投稿系统强制要求的场合
- png 的 `dpi` 至少 300，折线图还是建议 pdf
- 用 `fig.savefig` 而不是 `plt.savefig`，避免当前图被清空后存出空白
- 文件命名沿用 figs 目录的编号规则，01_overview 这种

## 7. 放进论文

```latex
\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.8\textwidth]{figs/01_overview.pdf}
    \caption{样本期内各变量的变化趋势}
    \label{fig:overview}
\end{figure}
```

caption、label 和浮动位置的细节见[插入图片指南](./guidance-on-inserting-figures.md)。

## 8. 常见坑

- 存了 png 再插入，打印出来发虚，论文一律先存 pdf
- figsize 随手设得很大，插入时缩到版心，字全都变小
- 图里用 `plt.title` 又加 LaTeX caption，标题重复，直接删掉 `plt.title`
- 默认字体是 DejaVu，和正文的 Times 不搭，改 `font.serif` 或开 `text.usetex`
- 图例挡住数据，用 `ax.legend(loc="best")`，或者把图例放到图外
- 中文显示成方块，检查字体列表和 `axes.unicode_minus`
- 保存路径不存在会报错，先保证 figs 目录在
- 用了 `constrained_layout=True` 就不要再调 `tight_layout()`，两者会打架
