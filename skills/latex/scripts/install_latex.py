#!/usr/bin/python3
# -*- coding: utf-8 -*-
#
# Copyright (C) 2026 - Present Song Tan, Inc. All Rights Reserved
#
# @Author : Song Tan
# @File   : latex/scripts/install_latex.py

"""Install the LaTeX toolchain used by the repository."""

import os
import platform
import shutil
import subprocess
import sys
from collections.abc import Mapping

from check_latex import check_latex, tex_environment


def install_packages(system: str, environment: Mapping[str, str]) -> None:
    search_path = environment["PATH"]
    if system == "Darwin":
        brew = shutil.which("brew", path=search_path)
        if brew is None:
            raise RuntimeError("未找到 Homebrew。请先安装 Homebrew（https://brew.sh/），或直接安装 MacTeX。")
        subprocess.run([brew, "install", "--cask", "mactex-no-gui"], check=True, env=environment)
        return

    apt_get = shutil.which("apt-get", path=search_path)
    if system != "Linux" or apt_get is None:
        raise RuntimeError("自动安装支持 macOS 和使用 APT 的 Linux。请安装系统对应的 TeX Live，再运行 check_latex.py。")

    prefix = []
    if os.geteuid() != 0:
        sudo = shutil.which("sudo", path=search_path)
        if sudo is None:
            raise RuntimeError("安装需要管理员权限。请在有 sudo 的账号下运行，或由管理员安装。")
        prefix = [sudo]

    packages = [
        "latexmk",
        "texlive-xetex",
        "texlive-lang-chinese",
        "texlive-latex-extra",
        "texlive-fonts-recommended",
        "texlive-bibtex-extra",
        "biber",
    ]
    subprocess.run([*prefix, apt_get, "update"], check=True, env=environment)
    subprocess.run([*prefix, apt_get, "install", *packages], check=True, env=environment)


def main() -> int:
    environment = tex_environment()
    if check_latex(environment):
        print("当前 LaTeX 环境可用，跳过安装。")
        return 0

    try:
        install_packages(platform.system(), environment)
    except RuntimeError as error:
        print(error, file=sys.stderr)
        return 1
    except subprocess.CalledProcessError as error:
        print(f"安装失败，包管理器退出码为 {error.returncode}。请查看上方输出。", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"无法运行包管理器：{error}", file=sys.stderr)
        return 1
    return 0 if check_latex(tex_environment()) else 1


if __name__ == "__main__":
    sys.exit(main())
