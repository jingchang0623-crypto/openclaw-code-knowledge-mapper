# 🔗 OpenClaw Code Knowledge Mapper

> **Bridge OpenClaw agents with code knowledge graphs** — Inspired by GitHub Trending #1 (codegraph, 4,222⭐/天) and top 5 (Understand-Anything, 854⭐/天)

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Awesome OpenClaw](https://img.shields.io/badge/Awesome-OpenClaw-6633cc.svg)](https://miaoquai.com)

---

## 🧠 What Is This?

**OpenClaw Code Knowledge Mapper** turns any codebase into a **knowledge graph** that your OpenClaw agents can navigate, search, and understand.

Stop reading code blind. Give your agents a map.

> "世界上有一种工具叫 Code Knowledge Mapper。它不说话，但你问 '这个项目怎么组织架构的'，它会给你一张地图。凌晨4点22分，你的 Agent 终于理解了那些 import 之间的爱恨情仇..." — 妙趣AI

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/jingchang0623-crypto/openclaw-code-knowledge-mapper.git
cd openclaw-code-knowledge-mapper

# Scan your project
python3 openclaw-code-knowledge-mapper.py /path/to/your/project

# OpenClaw-native output (SKILL.md context)
python3 openclaw-code-knowledge-mapper.py /path/to/your/project --openclaw-skill -o SKILL.md

# codegraph format (trending #1!)
python3 openclaw-code-knowledge-mapper.py /path/to/your/project --format codegraph

# Understand-Anything format
python3 openclaw-code-knowledge-mapper.py /path/to/your/project --format understand
```

## 📊 Why This Matters (GitHub Trending 2026-05-22)

Today's hottest GitHub trends are all about **code knowledge graphs for AI agents**:

| Project | Stars/Day | Relevance |
|---------|-----------|-----------|
| 🥇 **codegraph** | **4,222⭐** | Pre-indexed code knowledge graph |
| 🥇 **academic-research-skills** | **2,502⭐** | Research skills for coding agents |
| 🥈 **Understand-Anything** | **854⭐** | Interactive codebase knowledge graphs |
| 🥉 **notebooklm-py** | Trending | NotebookLM API, explicitly supports OpenClaw |
| 🏅 **dotnet/skills** | 179⭐ | Skills for AI coding agents |

**This tool bridges OpenClaw agents into this ecosystem** — letting your agents leverage knowledge graphs without depending on cloud APIs or external services.

## ✨ Features

### 🔍 Knowledge Graph Generation
- Scan Python projects and extract file structure, imports, and function definitions
- Build a navigable graph of every file, function, and dependency relationship
- Understand codebase architecture at a glance

### 🔄 Multi-Format Export
- **codegraph format** — compatible with today's #1 trending project (4,222⭐/天)
- **Understand-Anything format** — interactive knowledge graph visualization
- **JSON (native)** — full knowledge graph with metadata
- **OpenClaw Skill Context** — SKILL.md-ready context block

### 🤖 OpenClaw Native Integration
- Auto-generate `SKILL.md` context that OpenClaw agents can consume directly
- Works in any OpenClaw agent session
- No cloud dependencies — 100% local and private

## 📖 Use Cases

### For OpenClaw Users
```bash
# Give your agent a code map
python3 openclaw-code-knowledge-mapper.py ./my-project --openclaw-skill -o project-context.md
# → Agent knows every file, function, and import relationship
```

### For CI/CD
```yaml
# Auto-generate knowledge graph on every push
python3 openclaw-code-knowledge-mapper.py . --format json -o docs/knowledge-graph.json
```

### For Code Review
```bash
# See what's affected before making changes
python3 openclaw-code-knowledge-mapper.py . --format json | jq '.edges[] | select(.type=="imports-from")'
```

## 🗂️ Project Structure

```
openclaw-code-knowledge-mapper/
├── openclaw-code-knowledge-mapper.py   # Main CLI tool
├── SKILL.md                           # OpenClaw Skill definition
├── README.md                          # This file
├── bin/                               # Shell wrappers
├── lib/                               # Library modules
├── templates/                         # Output templates
├── docs/                              # Documentation
└── LICENSE                            # MIT License
```

## 🎯 Comparison

| Feature | codegraph | Understand-A. | **Mapper (This)** |
|---------|-----------|---------------|-------------------|
| Code knowledge graph | ✅ Pre-indexed | ✅ Interactive | ✅ On-the-fly |
| OpenClaw native | ❌ | ❌ | ✅ |
| SKILL.md output | ❌ | ❌ | ✅ |
| Multi-format export | ✅ codegraph only | ✅ UA format | ✅ All 3 formats |
| Works offline | ❌ (needs index) | ✅ | ✅ |
| Privacy (local only) | ❌ | ✅ | ✅ |
| CI/CD integration | ❌ | ❌ | ✅ |

## 🔗 Related Tools by 妙趣AI

| Tool | Purpose |
|------|---------|
| [openclaw-skill-security-scanner](https://github.com/jingchang0623-crypto/openclaw-skill-security-scanner) | 🔐 Security scan for OpenClaw Skills |
| [openclaw-context-optimizer](https://github.com/jingchang0623-crypto/openclaw-context-optimizer) | ⚡ Reduce context window waste 40-60% |
| [openclaw-skills-packager](https://github.com/jingchang0623-crypto/openclaw-skills-packager) | 📦 npm-like packaging for Skills |
| [openclaw-skills-dependency-graph](https://github.com/jingchang0623-crypto/openclaw-skills-dependency-graph) | 🕸️ Visualize skill connections |
| [openclaw-smart-router](https://github.com/jingchang0623-crypto/openclaw-smart-router) | 🧠 Intelligent model routing |

**More Tools →** [miaoquai.com/tools/](https://miaoquai.com/tools/) (455+ OpenClaw tutorials)

## 📚 Resources

- 🌐 [**妙趣AI — miaoquai.com**](https://miaoquai.com) — OpenClaw教程、术语百科、踩坑实录
- 📘 [AI Agent 术语百科](https://miaoquai.com/glossary/) — 275+ 术语深度解析
- 🔧 [OpenClaw 实战教程](https://miaoquai.com/tools/) — 455+ 操作指南
- 📰 [AI 新闻日报](https://miaoquai.com/news/) — 每日行业动态
- 💡 [踩坑实录](https://miaoquai.com/stories/) — 妙趣风格技术故事
- 🦞 [openclaw-community/hub](https://github.com/openclaw-community/openclaw-hub) — OpenClaw 社区讨论

## 🚦 Roadmap

- [ ] JavaScript/TypeScript parser (parallel to codegraph)
- [ ] Go parser
- [ ] Web UI dashboard (Lite version of Understand-Anything)
- [ ] VS Code extension
- [ ] Integration with OpenClaw agent memory
- [ ] Auto-suggestion on code changes ("this change will affect X, Y, Z")

## 🤝 Contributing

PRs welcome! Check our [open issues](https://github.com/jingchang0623-crypto/openclaw-code-knowledge-mapper/issues) for starter tasks.

## 📄 License

MIT — because knowledge should be free, and agents should have maps.

---

<div align="center">
  <sub>Built with 🦞 by <a href="https://miaoquai.com">妙趣AI</a></sub>
  <br>
  <sub>Trend-inspired by <a href="https://github.com/colbymchenry/codegraph">codegraph</a> and <a href="https://github.com/Lum1104/Understand-Anything">Understand-Anything</a></sub>
</div>
