#!/usr/bin/env python3
"""Create the optional generic workspace; never replace existing files."""
import argparse
from pathlib import Path
import shutil


def initialize(root):
    root=Path(root).resolve()
    targets={
      'Obsidian-Vault/00 Dashboard/Research Dashboard.md': '# Research Dashboard\n\n[[Literature Reading Queue]] · [[ChatGPT Session Index]]\n',
      'Obsidian-Vault/02 Literature/Reading Queue/Literature Reading Queue.md': '# Literature Reading Queue\n\n暂无实际阅读记录。\n',
      'Obsidian-Vault/10 ChatGPT Research Sessions/ChatGPT Session Index.md': '# ChatGPT Session Index\n\n尚无真实导入。\n',
      '.gitignore': 'Obsidian-Vault/10 ChatGPT Research Sessions/\nObsidian-Vault/98 Attachments/\nResources/\n__pycache__/\n'}
    templates=Path(__file__).resolve().parents[1]/'assets/templates'
    for p in templates.glob('*.md'):
        targets['Obsidian-Vault/99 Templates/'+p.name]=p.read_text()
    # Reject both existing files and symlink escapes before any content writes.
    for rel in targets:
        dest=root/rel
        if dest.exists() or dest.is_symlink(): raise FileExistsError(str(dest))
        if root not in dest.resolve().parents: raise ValueError('Path escapes workspace')
    dirs=['03 Concepts','10 ChatGPT Research Sessions/Import Inbox','10 ChatGPT Research Sessions/Conversation Archives','10 ChatGPT Research Sessions/Reading Sessions','10 ChatGPT Research Sessions/Questions and Answers','10 ChatGPT Research Sessions/Derivations','10 ChatGPT Research Sessions/Reading Progress','98 Attachments']
    for name in dirs:
        dest=root/'Obsidian-Vault'/name
        if root not in dest.resolve().parents: raise ValueError('Path escapes workspace')
    for rel,text in targets.items():
        dest=root/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('x',encoding='utf-8') as f:f.write(text)
    for name in dirs:(root/'Obsidian-Vault'/name).mkdir(parents=True,exist_ok=True)
    (root/'Project-Management').mkdir(exist_ok=True)
    return root

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',required=True,type=Path)
    print(initialize(p.parse_args().root))
