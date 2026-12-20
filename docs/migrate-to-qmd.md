# One-off migration from OPENCNTX search to QMD

[Overview](../README.md) · [Get started](start-here.md) · [How it works](how-it-works.md) · [Workspace](workspace.md) · [Commands](commands.md) · [Security](security.md) · [All guides](README.md)

OPENCNTX 2.0 removes its local FTS index and search commands. Use QMD directly
for document retrieval. This migration does not convert source files or
OPENCNTX technique/adoption records.

## 1. Add a QMD collection

Use the current Node.js LTS release (26.x as of 2026-12-20) and install QMD
from its [official package](https://github.com/tobi/qmd). Check the
[Node.js release schedule](https://nodejs.org/en/about/previous-releases)
when setting up a new machine. Choose a source folder explicitly; do not index
generated packages, private folders, or a whole home directory by default.

```sh
npm install -g @tobilu/qmd
qmd collection add /absolute/path/to/notes --name notes
qmd context add qmd://notes "Project notes and decisions"
qmd update
qmd search "the topic you need" -c notes
```

For project documentation, add its Markdown folder rather than the repository
root when generated or private files are present. Review the collection with
`qmd collection show notes` and `qmd ls notes`.

## 2. Add semantic search only when useful

`qmd search` uses lexical retrieval and needs no embedding pass. For semantic
retrieval, generate local embeddings once with `qmd embed` and compare
`qmd vsearch` against keyword results. `qmd query` adds expansion and
reranking; it can be much slower and download additional models. Keep it
optional unless representative queries show a useful improvement.

Run `qmd update` after source changes before relying on results. Open the
returned source and verify the current text; indexed snippets can be stale
until refresh completes.

## 3. Remove obsolete OPENCNTX search files

After confirming QMD can search the source, remove only the old derived search
artifacts from each project root. Keep other `.opencntx` records:

```sh
rm -f .opencntx/index-v1.json .opencntx/search-v2.json .opencntx/search-v2.sqlite
```

PowerShell:

```powershell
Remove-Item -ErrorAction SilentlyContinue .opencntx/index-v1.json, .opencntx/search-v2.json, .opencntx/search-v2.sqlite
```

If you selected a custom `--index` path, remove that file only after checking
it is an OPENCNTX-generated index.

The removed OPENCNTX commands are `knowledge index build/status/search` and
`preview-search`. Existing context packages and source documents remain
ordinary files. There is no OPENCNTX-to-QMD wrapper to install or maintain.

## Agent setup

Use the [official QMD skill](https://github.com/tobi/qmd/blob/main/skills/qmd/SKILL.md)
for on-demand agent instructions. Configure the `qmd mcp` server only in
hosts that need searchable tools. Keep collections
scoped and review QMD's local project-config trust prompts before approving
commands or paths. QMD setup is outside OPENCNTX and does not add context to
every prompt by itself.

[QMD README and MCP setup](https://github.com/tobi/qmd) ·
[Knowledge and search](knowledge-layer.md) · [Roadmap](roadmap.md)
