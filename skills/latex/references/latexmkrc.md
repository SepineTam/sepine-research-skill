# latexmkrc 字段说明

## 1. latexmkrc 是什么

latexmk 的配置文件，用 Perl 语法写，放在项目根目录会自动读取。用户目录下的 `.latexmkrc` 会作为全局配置被读取。

命令行选项和这个文件互相配合，常用选项如下。

| 选项 | 作用 |
| --- | --- |
| `-pvc` | 持续监视文件变化并重新编译 |
| `-c` | 清理中间文件 |
| `-C` | 清理中间文件，连同生成的 pdf 一起删掉 |
| `-outdir=DIR` | 指定输出目录 |
| `-jobname=NAME` | 指定输出文件名 |
| `-g` | 强制重新完整编译 |
| `-pdf`、`-xelatex`、`-lualatex` | 切换 `$pdf_mode` 对应的取值 |

同一个配置在命令行和 rc 文件里都出现时，命令行优先。

变量有三种写法，标量用 `$`，数组用 `@`，哈希用 `%`，每条语句以分号结尾。

```perl
$pdf_mode = 1;
@default_files = ('main.tex');
```

## 2. 输出与编译模式

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| `$pdf_mode` | `0` | 选择生成 pdf 的方式，取值见下表 |
| `$out_dir` | `''` | 输出目录，等价于命令行 `-outdir` |
| `$aux_dir` | 同 `$out_dir` | 中间文件目录 |
| `$jobname` | `''` | 输出文件名，等价于 `-jobname` |

`$pdf_mode` 的取值

| 取值 | 含义 |
| --- | --- |
| `0` | 不生成 pdf |
| `1` | pdflatex 直接生成 pdf |
| `2` | latex 生成 dvi，dvips 转 ps，ps2pdf 转 pdf |
| `3` | latex 生成 dvi，dvipdf 转 pdf |
| `4` | lualatex 生成 pdf |
| `5` | xelatex 生成 pdf |

模板里用 `$pdf_mode = 1` 再把 `$pdflatex` 改写成 xelatex，效果和 `$pdf_mode = 5` 相同，都是调用 xelatex，只是两种写法。

## 3. 编译引擎命令

这些变量的值是命令模板，latexmk 执行时会把占位符替换成实际文件名。

| 字段 | 默认命令 | 作用 |
| --- | --- | --- |
| `$pdflatex` | `pdflatex %O %S` | pdflatex 引擎 |
| `$latex` | `latex %O %S` | latex 引擎 |
| `$lualatex` | `lualatex %O %S` | lualatex 引擎 |
| `$xelatex` | `xelatex %O %S` | xelatex 引擎 |
| `$bibtex` | `bibtex %O %B` | BibTeX |
| `$biber` | `biber %O %B` | Biber |
| `$makeindex` | `makeindex %O -o %D %S` | 索引 |
| `$makeglossaries` | `makeglossaries %O %B` | 术语表 |
| `$dvips` | `dvips %O -o %D %S` | dvi 转 ps |
| `$ps2pdf` | `ps2pdf %O %S %D` | ps 转 pdf |
| `$dvipdf` | `dvipdf %O %S %D` | dvi 转 pdf |

占位符的含义

| 占位符 | 含义 |
| --- | --- |
| `%O` | 传给命令的选项 |
| `%S` | 源文件 |
| `%D` | 目标文件 |
| `%B` | 主文件名，不带扩展名 |

## 4. 编译行为控制

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| `$max_repeat` | `5` | 最多重复编译几轮，超过后会提示可能不收敛 |
| `$silent` | `0` | 设为 1 时只输出错误信息 |
| `$bibtex_use` | `1` | 0 从不运行 bibtex，1 仅当 bib 文件存在时运行，2 即使 bib 文件缺失也运行 |
| `$recorder` | `1` | 让引擎生成 `.fls` 文件，latexmk 靠它记录依赖 |

## 5. 文件与依赖

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| `@default_files` | `('')` | 命令行没给文件时编译谁，留空时按当前目录推断，实际项目建议写 `('main.tex')` |
| `$clean_ext` | `''` | `latexmk -c` 时额外清理的扩展名，如 `'synctex.gz'` |
| `@generated_exts` | 常见中间文件扩展名 | 声明哪些是生成的中间文件，默认包含 aux、bbl、idx、toc 等 |
| `$hash_calc_ignore_pattern` | 空 | 按扩展名索引的哈希，值是一个正则，计算文件哈希时匹配到的行会被忽略 |

`add_cus_dep` 用来注册自定义依赖，四个参数依次是源扩展名、目标扩展名、是否处理子目录、转换函数的子程序名。比如把 svg 转成 pdf

```perl
add_cus_dep('svg', 'pdf', 0, 'svg2pdf');
sub svg2pdf {
    system("rsvg-convert -f pdf -o \"$_[0].pdf\" \"$_[0].svg\"");
}
```

`$hash_calc_ignore_pattern` 的典型用法是忽略 pdf 里每次都变的创建时间，避免 latexmk 误判文件被修改

```perl
$hash_calc_ignore_pattern{'pdf'} = '^/CreationDate';
```

## 6. 预览与监视

| 字段 | 默认值 | 作用 |
| --- | --- | --- |
| `$preview_continuous_mode` | `0` | 由 `-pvc` 置为 1，之后 latexmk 循环监视改动并重新编译 |
| `$sleep_time` | `2` | 监视循环的轮询间隔，单位秒 |
| `$pdf_previewer` | 系统默认 | 打开 pdf 的命令 |
| `$dvi_previewer` | 系统默认 | 打开 dvi 的命令 |
| `$ps_previewer` | 系统默认 | 打开 ps 的命令 |

在 VS Code 里预览交给 LaTeX Workshop，这几项一般不用配置。

## 7. 常用写法示例

xelatex 编译，产物放到 build 目录

```perl
$pdf_mode = 1;
$pdflatex = 'xelatex -synctex=1 -interaction=nonstopmode -file-line-error %O %S';
$out_dir = 'build';
$aux_dir = 'build';
@default_files = ('main.tex');
```

lualatex 编译

```perl
$pdf_mode = 4;
$lualatex = 'lualatex -synctex=1 -interaction=nonstopmode -file-line-error %O %S';
```

最小配置，使用默认的 pdflatex

```perl
$pdf_mode = 1;
```
