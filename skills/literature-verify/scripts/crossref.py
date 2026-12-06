#!/usr/bin/python3
# -*- coding: utf-8 -*-
#
# Copyright (C) 2026 - Present Song Tan, Inc. All Rights Reserved
#
# @Author : Song Tan
# @Email  : sepinetam@gmail.com
# @File   : literature-verify/scripts/crossref.py

from __future__ import annotations

import argparse
import json
import os
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = "https://api.crossref.org/works"


def _request(url: str) -> dict:
    mailto = os.getenv("CROSSREF_MAILTO", "")
    headers = {"User-Agent": f"literature-verify/0.1 (mailto:{mailto})"}
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            raise LookupError(f"Not found: {url}") from exc
        detail = exc.read().decode("utf-8", errors="replace")[:300]
        raise RuntimeError(f"HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Request failed: {exc.reason}") from exc


def _summarize(item: dict) -> dict:
    authors = []
    for author in item.get("author", []) or []:
        name = " ".join(
            part for part in (author.get("given"), author.get("family")) if part
        )
        if name:
            authors.append(name)

    date_parts = (item.get("issued") or {}).get("date-parts") or [[None]]
    return {
        "doi": item.get("DOI"),
        "title": (item.get("title") or [""])[0],
        "authors": authors,
        "year": date_parts[0][0],
        "container": (item.get("container-title") or [""])[0],
        "type": item.get("type"),
        "publisher": item.get("publisher"),
        "url": item.get("URL"),
    }


def get_doi(doi: str) -> dict:
    payload = _request(f"{BASE_URL}/{urllib.parse.quote(doi, safe='/')}")
    return _summarize(payload["message"])


def search(query: str, limit: int = 5) -> list[dict]:
    params = urllib.parse.urlencode({"query.bibliographic": query, "rows": limit})
    payload = _request(f"{BASE_URL}?{params}")
    return [_summarize(item) for item in payload["message"]["items"]]


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Query Crossref to verify academic references."
    )
    subcommands = parser.add_subparsers(dest="command", required=True)

    doi = subcommands.add_parser("doi", help="Look up a work by DOI")
    doi.add_argument("doi")

    search_command = subcommands.add_parser("search", help="Search works by title")
    search_command.add_argument("query")
    search_command.add_argument("--limit", type=int, default=5)

    args = parser.parse_args(argv)
    if args.command == "doi":
        result = get_doi(args.doi)
    else:
        result = search(args.query, args.limit)

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
