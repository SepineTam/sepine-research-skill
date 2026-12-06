#!/usr/bin/python3
# -*- coding: utf-8 -*-
#
# Copyright (C) 2026 - Present Song Tan, Inc. All Rights Reserved
#
# @Author : Song Tan
# @Email  : sepinetam@gmail.com
# @File   : literature-verify/scripts/openalex.py

from __future__ import annotations

import argparse
import json
import os
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = "https://api.openalex.org/works"


def _request(url: str) -> dict:
    mailto = os.getenv("OPENALEX_MAILTO", "")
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
    for authorship in item.get("authorships", []) or []:
        name = (authorship.get("author") or {}).get("display_name")
        if name:
            authors.append(name)

    location = item.get("primary_location") or {}
    source = location.get("source") or {}
    return {
        "id": item.get("id"),
        "doi": item.get("doi"),
        "title": item.get("title"),
        "authors": authors,
        "year": item.get("publication_year"),
        "container": source.get("display_name"),
        "type": item.get("type"),
        "cited_by_count": item.get("cited_by_count"),
        "url": item.get("id"),
    }


def get_doi(doi: str) -> dict:
    doi = doi.removeprefix("https://doi.org/").removeprefix("http://doi.org/")
    params = {"filter": f"doi:{doi}"}
    mailto = os.getenv("OPENALEX_MAILTO")
    if mailto:
        params["mailto"] = mailto

    payload = _request(f"{BASE_URL}?{urllib.parse.urlencode(params)}")
    results = payload.get("results") or []
    if not results:
        raise LookupError(f"No OpenAlex record for DOI: {doi}")
    return _summarize(results[0])


def search(query: str, limit: int = 5) -> list[dict]:
    params = {"search": query, "per-page": limit}
    mailto = os.getenv("OPENALEX_MAILTO")
    if mailto:
        params["mailto"] = mailto

    payload = _request(f"{BASE_URL}?{urllib.parse.urlencode(params)}")
    return [_summarize(item) for item in payload.get("results", [])]


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Query OpenAlex to verify academic references."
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
