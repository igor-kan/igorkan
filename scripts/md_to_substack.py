#!/usr/bin/env python3
"""Convert Markdown drafts into Substack-friendly HTML.

Usage:
    python md_to_substack.py draft.md -o upload_me.html
"""
from pathlib import Path
import argparse
import re

try:
    import pypandoc
except ImportError:  # fallback lets the demo run without pypandoc installed
    pypandoc = None

CLASS_ATTR = re.compile(r'\s+class="[^"]*"')
FOOTNOTE_REF = re.compile(r'\[\^(\d+|[A-Za-z0-9_-]+)\]')
FOOTNOTE_DEF = re.compile(r'(?m)^\[\^(\d+|[A-Za-z0-9_-]+)\]:\s*(.+)$')


def sanitize_markdown(text: str) -> str:
    text = text.replace('\r\n', '\n').strip()
    text = text.replace('\u200b', '').replace('\ufeff', '')
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text + '\n'


def extract_footnotes(text: str):
    notes = dict(FOOTNOTE_DEF.findall(text))
    body = FOOTNOTE_DEF.sub('', text)
    return body, notes


def convert(text: str) -> str:
    if pypandoc is not None:
        html = pypandoc.convert_text(text, 'html', format='gfm')
    else:
        html = '<p>' + text.replace('&', '&amp;').replace('<', '&lt;') + '</p>'
    return CLASS_ATTR.sub('', html)


def convert_file(src: str, dst: str) -> int:
    raw = Path(src).read_text(encoding='utf-8')
    body, notes = extract_footnotes(sanitize_markdown(raw))
    html = convert(body)
    if notes:
        items = ''.join(f'<li id="fn{n}">{v}</li>' for n, v in notes.items())
        html += f'<section class="footnotes"><ol>{items}</ol></section>'
    Path(dst).write_text(html, encoding='utf-8')
    print(f"Wrote {dst} ({len(html)} bytes). Open in a browser to copy-paste.")
    return len(html)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inputs', nargs='+')
    ap.add_argument('-o', '--output', default=None)
    args = ap.parse_args()
    for src in args.inputs:
        dst = args.output if args.output and len(args.inputs) == 1 else \
              str(Path(src).with_suffix('.substack.html'))
        convert_file(src, dst)


if __name__ == '__main__':
    main()
