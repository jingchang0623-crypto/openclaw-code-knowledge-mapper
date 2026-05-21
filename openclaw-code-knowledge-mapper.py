#!/usr/bin/env python3
"""
openclaw-code-knowledge-mapper.py
🔗 OpenClaw Code Knowledge Mapper — Bridge OpenClaw agents with code knowledge graphs

Connects OpenClaw agents to the knowledge graph ecosystem (codegraph, Understand-Anything).
Analyzes codebases, generates knowledge graphs, and exports in multiple formats.

Author: 妙趣AI (miaoquai.com)
Trend: GitHub Trending 2026-05-22 — codegraph (4,222⭐/day), Understand-Anything (854⭐/day)
"""

import os
import json
import argparse
import subprocess
from pathlib import Path
from typing import Dict, List, Any, Optional
import re

VERSION = "1.0.0"

# ─── Core Knowledge Graph Builder ───────────────────────────────────────────────

class CodeKnowledgeMapper:
    """Build and export code knowledge graphs for OpenClaw agents."""

    def __init__(self, project_path: str):
        self.project_path = Path(project_path).resolve()
        self.nodes: List[Dict] = []
        self.edges: List[Dict] = []
        self.node_id = 0

    def _next_id(self) -> str:
        self.node_id += 1
        return f"n{self.node_id}"

    def scan_python_project(self) -> Dict[str, Any]:
        """Scan a Python project and build knowledge graph."""
        graph = {
            "metadata": {
                "source": str(self.project_path),
                "type": "python-project",
                "generator": "openclaw-code-knowledge-mapper",
                "version": VERSION,
                "trend": "GitHub Trending 2026-05-22: codegraph + Understand-Anything"
            },
            "nodes": [],
            "edges": []
        }

        py_files = list(self.project_path.rglob("*.py"))
        file_nodes = {}

        # Create file nodes
        for f in py_files:
            rel = str(f.relative_to(self.project_path))
            nid = self._next_id()
            file_nodes[rel] = nid
            graph["nodes"].append({
                "id": nid,
                "type": "file",
                "label": f.name,
                "path": rel,
                "size": f.stat().st_size if f.exists() else 0
            })

        # Parse imports and function definitions
        for f in py_files:
            rel = str(f.relative_to(self.project_path))
            src_id = file_nodes.get(rel)
            if not src_id:
                continue

            try:
                content = f.read_text(errors="ignore")
            except Exception:
                continue

            # Extract imports
            imports = re.findall(r"(?:from\s+(\S+)\s+)?import\s+([\w,\s]+)", content)
            for from_mod, names in imports:
                if from_mod:
                    # from X import Y
                    for name in [n.strip() for n in names.split(",")]:
                        tgt = self._find_target_node(graph, from_mod.replace(".", "/"))
                        if tgt:
                            graph["edges"].append({
                                "source": src_id,
                                "target": tgt,
                                "type": "imports-from"
                            })

            # Extract function definitions
            funcs = re.findall(r"def\s+(\w+)\s*\(", content)
            for func in funcs[:20]:  # limit per file
                fid = self._next_id()
                graph["nodes"].append({
                    "id": fid,
                    "type": "function",
                    "label": func,
                    "file": rel
                })
                graph["edges"].append({
                    "source": src_id,
                    "target": fid,
                    "type": "defines"
                })

        # Summary stats
        graph["metadata"]["stats"] = {
            "total_files": len([n for n in graph["nodes"] if n["type"] == "file"]),
            "total_functions": len([n for n in graph["nodes"] if n["type"] == "function"]),
            "total_edges": len(graph["edges"])
        }

        return graph

    def _find_target_node(self, graph: Dict, mod_path: str) -> Optional[str]:
        """Find a node by module path."""
        for n in graph["nodes"]:
            if n.get("path", "").startswith(mod_path):
                return n["id"]
        return None

    def export_codegraph_format(self, graph: Dict) -> str:
        """Export in codegraph-compatible format."""
        cg = {
            "version": "1.0",
            "project": self.project_path.name,
            "files": [],
            "symbols": []
        }
        for n in graph["nodes"]:
            if n["type"] == "file":
                cg["files"].append({
                    "path": n["path"],
                    "size": n.get("size", 0)
                })
            elif n["type"] == "function":
                cg["symbols"].append({
                    "name": n["label"],
                    "file": n.get("file", ""),
                    "kind": "function"
                })
        return json.dumps(cg, indent=2, ensure_ascii=False)

    def export_understand_format(self, graph: Dict) -> str:
        """Export in Understand-Anything compatible format."""
        ua = {
            "project": self.project_path.name,
            "generated_by": "openclaw-code-knowledge-mapper",
            "knowledge_graph": graph
        }
        return json.dumps(ua, indent=2, ensure_ascii=False)

    def generate_openclaw_skill_context(self, graph: Dict) -> str:
        """Generate SKILL.md context from knowledge graph."""
        stats = graph["metadata"].get("stats", {})
        lines = [
            "# Codebase Knowledge Graph Context",
            "",
            f"Project: {self.project_path.name}",
            f"Files: {stats.get('total_files', 0)} | Functions: {stats.get('total_functions', 0)}",
            "",
            "## Key Files",
        ]
        for n in graph["nodes"]:
            if n["type"] == "file":
                lines.append(f"- `{n['path']}` ({n.get('size', 0)} bytes)")

        lines += ["", "## Import Relationships"]
        for e in graph["edges"]:
            if e["type"] == "imports-from":
                src = self._node_label(graph, e["source"])
                tgt = self._node_label(graph, e["target"])
                lines.append(f"- {src} → {tgt}")

        return "\n".join(lines)

    def _node_label(self, graph: Dict, nid: str) -> str:
        for n in graph["nodes"]:
            if n["id"] == nid:
                return n.get("label", nid)
        return nid


# ─── CLI Interface ─────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="🔗 OpenClaw Code Knowledge Mapper — Bridge OpenClaw with code knowledge graphs"
    )
    parser.add_argument("project", nargs="?", default=".", help="Project path to analyze")
    parser.add_argument("--format", choices=["json", "codegraph", "understand", "summary"],
                        default="json", help="Export format")
    parser.add_argument("--output", "-o", help="Output file (default: stdout)")
    parser.add_argument("--openclaw-skill", action="store_true",
                        help="Generate SKILL.md context for OpenClaw agents")
    parser.add_argument("--version", action="version", version=f"openclaw-code-knowledge-mapper {VERSION}")
    args = parser.parse_args()

    print(f"🔗 OpenClaw Code Knowledge Mapper v{VERSION}")
    print(f"📂 Scanning: {args.project}")
    print(f"📊 Trend: codegraph (4,222⭐/day) + Understand-Anything (854⭐/day)\n")

    mapper = CodeKnowledgeMapper(args.project)
    graph = mapper.scan_python_project()

    stats = graph["metadata"].get("stats", {})
    print(f"✅ Found {stats.get('total_files', 0)} files, {stats.get('total_functions', 0)} functions")

    if args.openclaw_skill:
        ctx = mapper.generate_openclaw_skill_context(graph)
        if args.output:
            Path(args.output).write_text(ctx)
            print(f"💾 Saved OpenClaw skill context to {args.output}")
        else:
            print(ctx)
        return

    if args.format == "json":
        output = json.dumps(graph, indent=2, ensure_ascii=False)
    elif args.format == "codegraph":
        output = mapper.export_codegraph_format(graph)
    elif args.format == "understand":
        output = mapper.export_understand_format(graph)
    elif args.format == "summary":
        output = json.dumps(graph["metadata"], indent=2, ensure_ascii=False)
    else:
        output = json.dumps(graph, indent=2, ensure_ascii=False)

    if args.output:
        Path(args.output).write_text(output)
        print(f"💾 Saved to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
