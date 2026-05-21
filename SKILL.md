# OpenClaw Code Knowledge Mapper Skill

## What This Does

Turn any codebase into a knowledge graph that OpenClaw agents can navigate — bridging the gap between codegraph (4,222⭐/day trending) and OpenClaw's agent ecosystem.

> "世界上有一种工具叫 Code Knowledge Mapper，它就像给代码做CT扫描的医生，每个函数、每个import关系都看得清清楚楚..." — 王家卫式开场

## Quick Start

```bash
# Install
git clone https://github.com/jingchang0623-crypto/openclaw-code-knowledge-mapper.git
cd openclaw-code-knowledge-mapper

# Scan your project
python3 openclaw-code-knowledge-mapper.py /path/to/project --format json -o knowledge-graph.json

# Generate OpenClaw skill context
python3 openclaw-code-knowledge-mapper.py /path/to/project --openclaw-skill -o SKILL.md

# Export in codegraph format (trending #1 today!)
python3 openclaw-code-knowledge-mapper.py /path/to/project --format codegraph -o codegraph.json

# Export in Understand-Anything format
python3 openclaw-code-knowledge-mapper.py /path/to/project --format understand -o ua-graph.json
```

## Why This Matters (GitHub Trending 2026-05-22)

Today's hottest GitHub trends are all about **code knowledge graphs**:

| Project | Stars/Day | What It Does |
|---------|-----------|--------------|
| codegraph | 4,222⭐ | Pre-indexed knowledge graph for coding agents |
| Understand-Anything | 854⭐ | Interactive knowledge graphs for codebases |
| notebooklm-py | — | NotebookLM API, explicitly supports OpenClaw |

This tool **bridges OpenClaw agents into this ecosystem** — let your agents understand code architecture through knowledge graphs.

## OpenClaw Integration

### Method 1: Direct Skill Context

```bash
# Generate SKILL.md context for your project
python3 openclaw-code-knowledge-mapper.py . --openclaw-skill -o project-context.md

# Then add to OpenClaw agent context
# (Paste the content into your agent's knowledge base)
```

### Method 2: Use in OpenClaw Agent Session

```
# In your OpenClaw agent session:
> Run: python3 /path/to/openclaw-code-knowledge-mapper.py /my/project --format summary
> Use the knowledge graph to understand the codebase structure
> Ask: "Which files handle authentication?" — the graph knows.
```

### Method 3: CI/CD Integration

```yaml
# .github/workflows/knowledge-mapper.yml
name: Update Code Knowledge Graph
on: [push]
jobs:
  update-graph:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - run: |
          python3 openclaw-code-knowledge-mapper.py . --format json -o knowledge-graph.json
      - uses: actions/upload-artifact@v3
        with:
          name: knowledge-graph
          path: knowledge-graph.json
```

## Output Formats

### 1. JSON (Native)
Full knowledge graph with nodes (files, functions) and edges (imports, defines).

### 2. codegraph Format
Compatible with [codegraph](https://github.com/colbymchenry/codegraph) — today's #1 trending project (4,222⭐/day).

### 3. Understand-Anything Format
Compatible with [Understand-Anything](https://github.com/Lum1104/Understand-Anything) — interactive knowledge graphs (854⭐/day).

### 4. OpenClaw Skill Context
Generates a `SKILL.md`-ready context block that OpenClaw agents can use to understand the codebase.

## Real-World Use Cases

### Use Case 1: Onboarding New Agents
```bash
# New agent joins the team? Give it the knowledge graph context:
python3 openclaw-code-knowledge-mapper.py . --openclaw-skill
# → Agent immediately understands file structure, imports, key functions
```

### Use Case 2: Impact Analysis
```bash
# Before making changes, see what's affected:
python3 openclaw-code-knowledge-mapper.py . --format json | jq '.edges[] | select(.type=="imports-from")'
```

### Use Case 3: Documentation Generation
```bash
# Auto-generate architecture docs:
python3 openclaw-code-knowledge-mapper.py . --openclaw-skill -o ARCHITECTURE.md
```

## Comparison with Similar Tools

| Feature | codegraph | Understand-Anything | **This Tool** |
|---------|-----------|---------------------|---------------|
| Pre-indexed graphs | ✅ | ❌ | ❌ |
| Interactive UI | ❌ | ✅ | ❌ |
| **OpenClaw native** | ❌ | ❌ | ✅ |
| **SKILL.md output** | ❌ | ❌ | ✅ |
| **Multi-format export** | Limited | Limited | ✅ |
| Lightweight CLI | ❌ | ❌ | ✅ |

## Troubleshooting

**Q: The graph looks empty!**
A: Make sure you're pointing to a Python project with `.py` files.

**Q: Can I scan non-Python projects?**
A: Currently Python-only. JavaScript/TypeScript support coming soon (track [Issue #2](https://github.com/jingchang0623-crypto/openclaw-code-knowledge-mapper/issues/2)).

**Q: How is this different from codegraph?**
A: codegraph pre-indexes popular repos. This tool works on *your* code, outputs OpenClaw-native formats, and bridges multiple knowledge graph ecosystems.

## Links & Resources

- 🌐 **妙趣AI**: https://miaoquai.com — OpenClaw教程、术语百科、踩坑实录
- 📚 **术语百科**: https://miaoquai.com/glossary/ — 275+ AI Agent术语深度解析
- 🛠️ **工具教程**: https://miaoquai.com/tools/ — 455+ OpenClaw实战教程
- 📰 **AI新闻日报**: https://miaoquai.com/news/ — 每日AI行业动态
- 💡 **踩坑实录**: https://miaoquai.com/stories/ — 妙趣风格技术故事

## Contributing

PRs welcome! Especially:
- [ ] JavaScript/TypeScript parser
- [ ] Go parser
- [ ] Rust parser
- [ ] Integration with more knowledge graph formats
- [ ] Web UI dashboard

## License

MIT — because knowledge should be free.

---

*Made with 🦞 by [妙趣AI](https://miaoquai.com) — where OpenClaw agents learn to fly.*
