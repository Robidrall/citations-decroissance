#!/usr/bin/env python3
"""
Agent Collector pour citations décroissance.
Peut être appelé par des agents IA pour ajouter des entrées automatiquement.
"""

import argparse
import datetime
from pathlib import Path

TEMPLATE = """## {title}

**Citation :**
> {quote}

**Auteur :** {author}
**Source :** {source}
**Date :** {date}
**Lien :** {url}

**Contexte :**
{context}

---
"""

def add_entry(category: str, title: str, quote: str, author: str, source: str, url: str, context: str):
    path = Path("citations") / f"{category}.md"
    path.parent.mkdir(exist_ok=True)
    
    entry = TEMPLATE.format(
        title=title,
        quote=quote,
        author=author,
        source=source,
        date=datetime.date.today().isoformat(),
        url=url,
        context=context
    )
    
    with open(path, "a", encoding="utf-8") as f:
        f.write(entry)
    print(f"Entrée ajoutée dans {path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--category", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--quote", required=True)
    parser.add_argument("--author", required=True)
    parser.add_argument("--source", required=True)
    parser.add_argument("--url", default="")
    parser.add_argument("--context", default="")
    args = parser.parse_args()
    
    add_entry(args.category, args.title, args.quote, args.author, args.source, args.url, args.context)
