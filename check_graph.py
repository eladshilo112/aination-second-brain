"""Read a local JSON graph. Never open locators or follow URLs."""
import json
from pathlib import Path
import re
import sys


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key!a}")
        result[key] = value
    return result


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(graph):
    schema = {
        "nodes": {"id", "label"},
        "sources": {"id", "locator", "revision", "status", "approval"},
        "edges": {"from", "verb", "to", "source"},
    }
    require(isinstance(graph, dict) and graph.keys() == schema.keys(), "graph fields")
    ids = set()
    nodes = set()
    sources = set()
    edges = set()
    for group, fields in schema.items():
        rows = graph[group]
        require(isinstance(rows, list) and rows, f"{group} must be a nonempty list")
        for index, row in enumerate(rows):
            at = f"{group}[{index}]"
            require(isinstance(row, dict) and row.keys() == fields, at + " fields")
            for key, value in row.items():
                require(isinstance(value, str) and value.strip(), at + " missing " + key)
            if group == "edges":
                require(row["from"] in nodes and row["to"] in nodes, at + " missing node")
                require(row["source"] in sources, at + " missing source")
                edge = tuple(row[k] for k in ("from", "verb", "to", "source"))
                require(edge not in edges, at + " duplicate edge")
                edges.add(edge)
                continue
            key = row["id"]
            require(re.fullmatch(r"[a-z][a-z0-9-]{0,63}", key), at + " invalid ID")
            require(key not in ids, at + " duplicate ID")
            ids.add(key)
            if group == "nodes":
                nodes.add(key)
            else:
                require(row["status"] == "approved", at + " unapproved evidence")
                sources.add(key)
    return f"PASS {len(nodes)} nodes, {len(sources)} sources, {len(edges)} edges"


def main(args):
    if len(args) != 1:
        print("Usage: python -B check_graph.py examples/graph.json", file=sys.stderr)
        return 2
    try:
        data = Path(args[0]).read_text(encoding="utf-8-sig")
        print(validate(json.loads(data, object_pairs_hook=unique_keys)))
    except (OSError, ValueError, RecursionError) as error:
        print(f"FAIL {error!a}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
