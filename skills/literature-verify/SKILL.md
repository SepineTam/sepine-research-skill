---
name: literature-verify
description: 验证学术文献引用是否真实存在、元数据是否正确。通过 Crossref 和 OpenAlex 按 DOI 或标题查询文献信息，适用于：(1) 检查参考文献中的条目是否真实存在；(2) 核对引用与原文的标题、作者、年份、期刊是否一致；(3) 通过标题查找 DOI 或其他标识；(4) 批量核查文献列表。
---

# Literature Verify

用于核验学术文献引用：确认文献是否真实存在，以及引用中的元数据是否准确。

## 判断文献是否真实

核心逻辑（注意看论证逻辑）：
逻辑 1: 有 DOI 就能查到信息，查到信息就能核对，核对一致就能证明文章存在，如不一致则可以进行修改；
逻辑 2: 文章可能会进行更新，如 arXiv 上有 v1 和 v2 甚至更多的版本，还有些 NBER 的工作论文可能在挂出来几年之后发在了期刊上。所以注意引用的版本不要被 doi 的检索结果所干扰，这种不同版本没检索到或者字段不一致不等于错误，如有多个冲突版本，选择最新的或者已发表版。
逻辑 3: 如果没找到的期刊，试图去其他渠道寻找，只要有两个独立的权威网站/信源能进行交叉验证，那就有理由说明该文章的存在性。

==> 当且仅当完全没有任何理由支持该文章存在的时候才认为该文章不存在。

## 脚本使用说明

核对步骤：

1. 有 DOI：用 `crossref.py doi` 或 `openalex.py doi` 查询；查不到，说明这个 DOI 无效。
2. 查到信息：核对标题、作者、年份是否与引用一致。
3. 一致：文章存在；不一致：引用可能有误，或 DOI 填错；查不到：存疑。

没有 DOI 时，用 `search` 按标题检索，再按同样的方式核对。

按 DOI 查询：

```bash
python3 <skill-base-dir>/scripts/crossref.py doi 10.3982/ECTA22363
python3 <skill-base-dir>/scripts/openalex.py doi 10.3982/ECTA22363
```

按标题检索：

```bash
python3 <skill-base-dir>/scripts/crossref.py search "Screening Property Rights for Innovation"
python3 <skill-base-dir>/scripts/openalex.py search "Screening Property Rights for Innovation"
```

两个脚本都输出 JSON。

## Resources

| 介绍 | 文件路径 | 描述 |
|---|---|---|
| Crossref | [crossref.py](./scripts/crossref.py) | 按 DOI 或标题查询 Crossref |
| OpenAlex | [openalex.py](./scripts/openalex.py) | 按 DOI 或标题查询 OpenAlex |
