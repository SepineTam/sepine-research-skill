#!/usr/bin/python3
# -*- coding: utf-8 -*-
#
# Copyright (C) 2026 - Present Song Tan, Inc. All Rights Reserved
#
# @Author : Song Tan
# @File   : latex/scripts/check_latex.py

"""Check XeLaTeX, Chinese typesetting, and BibTeX with a temporary document."""

import os
import shutil
import subprocess
import sys
from collections.abc import Mapping
from pathlib import Path
from tempfile import TemporaryDirectory


TEST_DOCUMENT = r"""
\documentclass{article}
\usepackage[fontset=fandol]{ctex}
\usepackage{booktabs}
\usepackage{natbib}
\begin{document}
中文编译测试 \citep{smoke}.
\begin{tabular}{lr}
\toprule
项目 & 数值 \\
\midrule
测试 & 1 \\
\bottomrule
\end{tabular}
\bibliographystyle{plainnat}
\bibliography{smoke}
\end{document}
"""

TEST_BIBLIOGRAPHY = """
@misc{smoke,
  author = {Doe, Jane},
  title = {LaTeX smoke test},
  year = {2024}
}
"""


def tex_environment() -> dict[str, str]:
    environment = os.environ.copy()
    search_path = environment.get("PATH", os.defpath)
    mactex_bin = Path("/Library/TeX/texbin")
    if shutil.which("xelatex", path=search_path) is None and (mactex_bin / "xelatex").is_file():
        search_path = os.pathsep.join((str(mactex_bin), search_path))
    environment["PATH"] = search_path
    return environment


def check_latex(environment: Mapping[str, str]) -> bool:
    search_path = environment["PATH"]
    tools = {name: shutil.which(name, path=search_path) for name in ("latexmk", "xelatex", "bibtex")}
    missing = [name for name, path in tools.items() if path is None]
    if missing:
        print(f"未找到必要命令：{', '.join(missing)}。", file=sys.stderr)
        return False

    for name, path in tools.items():
        print(f"{name}: {path}")

    try:
        with TemporaryDirectory(prefix="latex-check-") as temporary_directory:
            project = Path(temporary_directory)
            (project / "smoke.tex").write_text(TEST_DOCUMENT, encoding="utf-8")
            (project / "smoke.bib").write_text(TEST_BIBLIOGRAPHY, encoding="utf-8")
            result = subprocess.run(
                ["latexmk", "-norc", "-xelatex", "-interaction=nonstopmode", "-halt-on-error", "smoke.tex"],
                cwd=project,
                env=environment,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                errors="replace",
                timeout=120,
            )
            pdf = project / "smoke.pdf"
            bibliography = project / "smoke.bbl"
            if result.returncode != 0 or not pdf.is_file() or not bibliography.is_file():
                print("LaTeX 测试编译失败。最近的编译输出：", file=sys.stderr)
                print("\n".join(result.stdout.splitlines()[-35:]), file=sys.stderr)
                return False

            if "Missing character:" in (project / "smoke.log").read_text(encoding="utf-8", errors="replace"):
                print("LaTeX 已生成 PDF，但测试文档有缺字。请检查中文字体。", file=sys.stderr)
                return False
    except subprocess.TimeoutExpired:
        print("LaTeX 测试编译超过 120 秒。", file=sys.stderr)
        return False
    except OSError as error:
        print(f"LaTeX 测试无法完成：{error}", file=sys.stderr)
        return False

    print("检查通过，已用 XeLaTeX 和 BibTeX 生成含中文、表格和参考文献的 PDF。")
    if shutil.which("biber", path=search_path) is None:
        print("未找到 Biber。使用 biblatex 并指定 backend=biber 的项目还需要安装 Biber。")
    return True


if __name__ == "__main__":
    sys.exit(0 if check_latex(tex_environment()) else 1)
