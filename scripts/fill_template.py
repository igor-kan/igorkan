from pathlib import Path

TEMPLATE = '''---
title: "{title}"
subtitle: "{subtitle}"
author: "{author}"
date: "{date}"
---

> {quote} — {author}

## {h2a}

{topic_a}

## {h2b}

{topic_b}

## Revision history

- v1.0.0 - {date}
'''


def fill(out_path, **kw):
    text = TEMPLATE.format(**kw)
    Path(out_path).write_text(text, encoding="utf-8")
    return out_path


if __name__ == "__main__":
    out = fill(
        "my-new-article.qmd",
        title="My New Article",
        subtitle="A worked example of the template",
        author="Igor Kan",
        date="2026-02-07",
        quote="Structure is the kindness a writer shows their future self.",
        h2a="The Problem",
        topic_a="Describe what is broken or missing.",
        h2b="The Method",
        topic_b="Describe the fix in numbered steps.",
    )
    print("wrote", out)
