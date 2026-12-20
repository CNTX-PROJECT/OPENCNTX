# Project knowledge and search

[Overview](../README.md) · [Get started](start-here.md) · [Commands](commands.md) · [Migration](migrate-to-qmd.md) · [All guides](README.md)

OPENCNTX keeps its file-selection, packaging, and verification workflow. It no
longer maintains a project search index. Use QMD directly when you need
keyword or semantic retrieval; QMD owns its index, embeddings, and refreshes.
OPENCNTX does not wrap QMD or depend on Node.js.

## Search with QMD

Install QMD with the current Node.js LTS release, then add only the Markdown
folders you want searchable. As of 2026-12-20, Node 26 is the current LTS line;
check the [Node.js release schedule](https://nodejs.org/en/about/previous-releases)
when setting up a new machine. For example:

```sh
npm install -g @tobilu/qmd
qmd collection add ./docs --name project-docs
qmd context add qmd://project-docs "Current project documentation"
qmd update
qmd search "current roadmap" -c project-docs
```

Start with `qmd search` for fast keyword retrieval. If semantic matching helps
on your corpus, run `qmd embed` and use `qmd vsearch`. `qmd query` adds query
expansion and reranking; benchmark it on the target machine before making it
the default. Refresh changed sources with `qmd update` before relying on
results. Search results are discovery hints; open the source file to verify
current content.

Use the QMD CLI or its [official QMD skill](https://github.com/tobi/qmd/blob/main/skills/qmd/SKILL.md)
when needed. Add QMD's MCP server only to hosts that need direct tool access;
an always-on server is not required for ordinary project work. See the
[QMD project](https://github.com/tobi/qmd) for current MCP, trust, and model
instructions.

## Existing OPENCNTX workflows

The remaining `knowledge` commands concern technique cards, safe adoption,
visual integration, and footer rendering. They do not index or retrieve
project files. For the main workflow, use `opencntx init`, `opencntx pack`,
and `opencntx verify`.

## Boundaries

QMD is an external tool. OPENCNTX neither downloads models nor configures a
QMD collection. Exact source search remains available with `rg`; use QMD when
natural-language discovery across a notes corpus earns its extra model and
index cost.

[Security](security.md) · [Commands](commands.md) · [Migration](migrate-to-qmd.md)
