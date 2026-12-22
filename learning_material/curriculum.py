"""Registry of learning pages.

Each page is a Markdown file at learning_material/<section>/<slug>.md.
The first line ('# Title') is the title, the first '> ' line is the summary.
Phase membership comes from config.PHASES; patterns come from config.PATTERN_TOPIC.
"""
from __future__ import annotations

import re
from pathlib import Path

import config

SECTIONS = {
    "problem_solving_method": "foundations",
    "pattern_recognition": "foundations",
    "big_o": "complexity_analysis",
    "constraints_analysis": "complexity_analysis",
    "recursion_complexity": "complexity_analysis",
    "amortized_analysis": "complexity_analysis",
    "brute_force": "problem_solving_approaches",
    "hashing_frequency": "problem_solving_approaches",
    "prefix_suffix_sum": "problem_solving_approaches",
    "kadane": "problem_solving_approaches",
    "difference_array": "problem_solving_approaches",
    "matrix_traversal": "problem_solving_approaches",
    "two_pointers": "problem_solving_approaches",
    "sliding_window": "problem_solving_approaches",
    "sorting_based": "problem_solving_approaches",
    "binary_search": "problem_solving_approaches",
    "binary_search_on_answer": "problem_solving_approaches",
    "monotonic_stack": "problem_solving_approaches",
    "monotonic_queue": "problem_solving_approaches",
    "fast_slow_pointers": "problem_solving_approaches",
    "divide_and_conquer": "problem_solving_approaches",
    "backtracking": "problem_solving_approaches",
    "greedy": "problem_solving_approaches",
    "intervals": "problem_solving_approaches",
    "bit_manipulation": "problem_solving_approaches",
    "stack_queue_deque": "data_structures",
    "linked_list": "data_structures",
    "trees_bst": "data_structures",
    "heaps": "data_structures",
    "tries": "data_structures",
    "union_find": "data_structures",
    "graphs_bfs_dfs": "data_structures",
    "sorting_algorithms": "algorithms",
    "recursion": "algorithms",
    "topological_sort": "algorithms",
    "shortest_paths": "algorithms",
    "minimum_spanning_tree": "algorithms",
    "dp_1d": "algorithms",
    "dp_2d": "algorithms",
    "knapsack": "algorithms",
    "tree_dp": "algorithms",
    "graph_dp": "algorithms",
}

PYTHON_REFERENCE = Path(config.LEARNING_DIR) / "python_reference.md"


def page_path(slug: str) -> Path:
    return Path(config.LEARNING_DIR) / SECTIONS[slug] / f"{slug}.md"


def read_page(slug: str) -> str:
    path = page_path(slug)
    return path.read_text(encoding="utf-8") if path.exists() else f"# {slug}\n\n(Page missing: {path})"


def parse_header(text: str) -> tuple[str, str]:
    title, summary = "", ""
    for line in text.splitlines():
        if not title and line.startswith("# "):
            title = line[2:].strip()
        elif not summary and line.startswith("> "):
            summary = line[2:].strip()
        if title and summary:
            break
    return title, summary


def split_sections(text: str) -> list[tuple[str, str]]:
    """Split a page into (heading, body) pairs on '## ' headings."""
    parts = re.split(r"^## +", text, flags=re.M)
    out = []
    intro = parts[0].strip()
    if intro:
        out.append(("Overview", intro))
    for part in parts[1:]:
        heading, _, body = part.partition("\n")
        out.append((heading.strip(), body.strip()))
    return out


def section(text: str, keyword: str) -> str:
    """Body of the first section whose heading contains keyword (case-insensitive)."""
    for heading, body in split_sections(text):
        if keyword.lower() in heading.lower():
            return body
    return ""


def topic_patterns(slug: str) -> list[str]:
    return [p for p, s in config.PATTERN_TOPIC.items() if s == slug]


def all_topics() -> list[dict]:
    topics = []
    for phase in config.PHASES:
        for order, slug in enumerate(phase["topics"]):
            text = read_page(slug)
            title, summary = parse_header(text)
            topics.append({
                "slug": slug, "title": title or slug, "summary": summary,
                "section": SECTIONS[slug], "phase": phase["id"], "order_idx": order,
                "file_path": str(page_path(slug).relative_to(config.BASE_DIR)),
                "patterns": topic_patterns(slug),
            })
    return topics
