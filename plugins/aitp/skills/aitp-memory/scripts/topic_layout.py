"""Main-note layout shared by the topic checker and the reply hook."""
import re


def material_dirs(rules):
    top = rules["topLevel"]
    return set(rules.get("freeDirs", ())) | set(top.get("canonical", ())) | set(top.get("legacy", ()))


def current_entries(lines):
    """Yield (zero-based first line, text) for top-level list entries and table rows."""
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^[-*+]\s+|^\d+[.)]\s+", line):
            start = i
            i += 1
            while i < len(lines) and (not lines[i].strip() or lines[i][:1].isspace()):
                i += 1
            yield start, "\n".join(lines[start:i]).strip()
        elif ("|" in line and i + 1 < len(lines)
              and re.fullmatch(r"\s*\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)+\|?\s*", lines[i + 1])):
            i += 2
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                yield i, lines[i].strip()
                i += 1
        else:
            i += 1
