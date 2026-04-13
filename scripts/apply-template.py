#!/usr/bin/env python3
from pathlib import Path
import argparse

parser = argparse.ArgumentParser(description='Apply simple placeholder replacements in the operator template.')
parser.add_argument('root', help='Path to openclaw-operator-template')
parser.add_argument('--set', action='append', default=[], help='Replacement in KEY=VALUE form')
args = parser.parse_args()

root = Path(args.root)
replacements = {}
for item in args.set:
    if '=' not in item:
        raise SystemExit(f'Invalid --set value: {item}')
    k,v = item.split('=', 1)
    replacements['{{' + k + '}}'] = v

for path in root.rglob('*'):
    if not path.is_file():
        continue
    if path.suffix in {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.pdf'}:
        continue
    text = path.read_text()
    original = text
    for k,v in replacements.items():
        text = text.replace(k, v)
    if text != original:
        path.write_text(text)
        print(f'updated {path}')
