#!/usr/bin/env python3
"""Local-only transcript archiving. Standard library; never execute imported text."""
import argparse
from contextlib import contextmanager
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile

BASE = '10 ChatGPT Research Sessions'
READING_FIELDS = ['Paper','Pages / Sections Read','Reading Objectives','Original Source Statements','Chinese Translation','Core Definitions','Important Equations','ChatGPT Explanations','My Questions','Resolved Questions','Unresolved Questions','My Understanding','Research Insights','Next Reading Position','Original Conversation Link']

def safe_title(value):
    if not value or len(value)>180 or re.search(r'[\x00-\x1f/\\\[\]#|:*?<>]',value) or value in ('.','..'):
        raise ValueError('Unsafe or empty note title')
    return value

def contained(path, root):
    resolved = path.resolve()
    if resolved != root and root not in resolved.parents:
        raise ValueError('Path escapes project root: '+str(path))
    return resolved

def verbatim(text):
    runs = [len(x) for x in re.findall(r'`+',text)]
    fence = '`' * max(3, max(runs,default=0)+1)
    return fence+'text\n'+text+'\n'+fence

def frontmatter(kind, **fields):
    attrs = dict(type=kind, source_type='ai-explanation', verification_status='unverified', status='needs-review')
    attrs.update(fields)
    return '---\n'+''.join(k+': '+json.dumps(v,ensure_ascii=False)+'\n' for k,v in attrs.items())+'---\n'

def parse_transcript(source, raw):
    text = raw.decode('utf-8-sig')
    suffix = source.suffix.lower()
    if suffix not in ('.txt','.md','.json'):
        raise ValueError('Only UTF-8 TXT, Markdown, or explicit messages JSON is supported; assess HTML/PDF manually')
    if not text.strip():
        raise ValueError('Empty transcript')
    if suffix == '.json':
        obj=json.loads(text)
        messages=obj.get('messages') if isinstance(obj,dict) else obj
        if not isinstance(messages,list) or not messages:
            raise ValueError('Expected messages list; bulk conversations.json is not silently flattened')
        parsed=[]
        for message in messages:
            if not isinstance(message,dict): raise ValueError('Each message must be an object')
            role=message.get('role'); content=message.get('content')
            if role not in ('user','assistant','system','tool') or not isinstance(content,str):
                raise ValueError('Each message needs role and string content; multimodal formats require manual assessment')
            parsed.append((role,content))
        return text, parsed, 'explicit-messages-json'
    # Only this documented text format is extracted; original bytes remain authoritative.
    marks=list(re.finditer(r'^(User|Assistant):[ \t]*(.*)$',text,re.M))
    parsed=[]
    for i,m in enumerate(marks):
        end=marks[i+1].start() if i+1<len(marks) else len(text)
        parsed.append((m.group(1).lower(),(m.group(2)+'\n'+text[m.end():end]).strip()))
    return text, parsed, ('role-labelled-text-needs-review' if marks else 'opaque-text-no-role-inference')

@contextmanager
def project_lock(root):
    lock=contained(root/'Project-Management'/'.import.lock',root)
    lock.parent.mkdir(parents=True,exist_ok=True)
    try: lock.mkdir()
    except FileExistsError: raise RuntimeError('Import lock exists; check for another importer before manually removing a stale lock')
    try: yield
    finally: lock.rmdir()

def import_file(source, *, root, paper, conversation_date=None, url='', completeness='partial-transcript', topics=(), sections='', next_position=''):
    root=Path(root).resolve(); incoming=Path(source)
    source=contained(incoming if incoming.is_absolute() else root/incoming,root)
    vault=contained(root/'Obsidian-Vault',root)
    base=contained(vault/BASE,root)
    paper=safe_title(paper)
    topics=list(dict.fromkeys(safe_title(t) for t in topics))
    date_text=conversation_date or date.today().isoformat()
    date.fromisoformat(date_text)
    if completeness not in ('partial-transcript','complete-export'):
        raise ValueError('Invalid completeness')
    raw=source.read_bytes(); digest=hashlib.sha256(raw).hexdigest()
    text,messages,method=parse_transcript(source,raw)
    manifest=contained(base/'Import Inbox'/'import_manifest.json',root)
    with project_lock(root):
        state=json.loads(manifest.read_text()) if manifest.exists() else {'version':1,'imports':{}}
        if digest in state['imports']:
            prior=state['imports'][digest]
            if prior['paper']!=paper:
                raise ValueError('Same transcript already assigned to another paper; review the existing record')
            for rel in prior.get('outputs', []):
                if not contained(root/rel,root).exists():
                    raise RuntimeError('Existing derived note missing; review before repairing: '+rel)
            for rel,expected in prior['checksums'].items():
                p=contained(root/rel,root)
                if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=expected:
                    raise RuntimeError('Existing import missing/changed; review before repairing: '+rel)
            return dict(session_id=prior['session_id'],duplicate=True)
        archive=base/'Conversation Archives'
        archive.mkdir(parents=True,exist_ok=True)
        prefix='CR-'+date_text+'-'
        ids=[int(m.group(1)) for p in archive.glob(prefix+'*.md') if (m:=re.fullmatch(re.escape(prefix)+r'(\d+)\.md',p.name))]
        session_id=prefix+f'{max(ids,default=0)+1:03d}'
        targets={}
        def put(path, content):
            path=contained(path,root)
            if path.exists(): raise FileExistsError(str(path))
            targets[path]=content.encode('utf-8') if isinstance(content,str) else content
        raw_path=archive/(session_id+'.raw.txt')
        put(raw_path,raw)
        links=[]
        allnotes={p.stem:contained(p,root) for p in vault.rglob('*.md')}
        for topic in topics:
            if topic not in allnotes:
                put(vault/'03 Concepts'/'Imported Topics'/(topic+'.md'), frontmatter('concept',status='to-learn')+f'# {topic}\n\n待学习索引；来源会话 [[{session_id}]]。没有自动生成数学定理。\n')
            links.append('[['+topic+']]')
        # Add reliable title mentions to concept links, without inventing synonyms.
        for title,path in allnotes.items():
            if '03 Concepts' in str(path) and title.casefold() in text.casefold() and '[['+title+']]' not in links:
                links.append('[['+title+']]')
        paper_link='[['+paper+']]'
        if paper not in allnotes:
            put(vault/'02 Literature'/'Literature Notes'/(paper+'.md'),frontmatter('literature')+f'# {paper}\n\n仅由用户提供标题；metadata_status: pending。作者、年份、引用键与 PDF 均待核验。\n\n来源：[[{session_id}]]\n')
        archive_note=frontmatter('conversation-archive',source_type='user-note',session_id=session_id,paper=paper,conversation_date=date_text,import_method=method,import_completeness=completeness,sha256=digest)
        archive_note+=f'# {session_id}\n\n## Session ID\n{session_id}\n\n## Paper Title\n{paper_link}\n\n## Conversation Date\n{date_text}\n\n## Source Conversation URL\n'+verbatim(url or '未提供')+f'\n\n## Import Method\n{method}; local manual import\n\n## Import Completeness\n{completeness}（来自用户声明；工具不验证导出是否覆盖全部对话。）\n\n## Related Paper\n{paper_link}\n\n## Related Topics\n'+(' · '.join(links) or '待人工关联')+'\n\n## Processing Status\nneeds-review；没有自动确认任何解释或阅读完成。\n\n## Original Transcript\n'
        archive_note+='原始字节副本：['+raw_path.name+']('+raw_path.name+')；sha256: '+digest+'\n\n'+verbatim(text)+'\n'
        put(archive/(session_id+'.md'),archive_note)
        pairs=[]
        for i,(role,content) in enumerate(messages):
            if role=='user':
                answer=messages[i+1][1] if i+1<len(messages) and messages[i+1][0]=='assistant' else '未找到紧随的 assistant 回答；不自动补全。'
                pairs.append((content,answer))
        qa_links=[]
        for i,(question,answer) in enumerate(pairs,1):
            title=session_id+f' QA {i:03d}'; qa_links.append('[['+title+']]')
            fields={'Original Question':verbatim(question),'Context':f'[[{session_id}]] · {paper_link}','Short Answer':'待人工提炼；下方回答未经核验。','Detailed Explanation':verbatim(answer),'Equations':'保留在原文中，尚未抽取核验。','Assumptions':'待从论文核对，不从 AI 回答自动确认。','Examples':'待核对。','Related References':paper_link,'My Understanding':'用户尚未填写。','Remaining Confusion':'待人工整理。','Verification Status':'unverified'}
            put(base/'Questions and Answers'/(title+'.md'),frontmatter('qa',session_id=session_id)+'# '+title+'\n\n'+'\n\n'.join('## '+k+'\n'+v for k,v in fields.items()))
        session_title=session_id+' Reading Session'
        values={'Paper':paper_link,'Pages / Sections Read':verbatim(sections or '未提供；不推断读过页数。'),'Reading Objectives':'待用户填写。','Original Source Statements':'尚未定位论文原始命题。','Chinese Translation':'待人工逐段整理。','Core Definitions':' · '.join(links) or '待关联。','Important Equations':'尚未从原文定位。','ChatGPT Explanations':f'见 [[{session_id}]]；均 unverified。','My Questions':' · '.join(qa_links) or '未检测到可可靠提取的问题；请人工整理。','Resolved Questions':'无已确认解决记录。','Unresolved Questions':'所有新提取 Q&A 均需核验。','My Understanding':'用户尚未填写。','Research Insights':'待审核，不自动生成研究结论。','Next Reading Position':verbatim(next_position or '待用户确认。'),'Original Conversation Link':f'[[{session_id}]]'}
        put(base/'Reading Sessions'/(session_title+'.md'),frontmatter('reading-session',session_id=session_id)+'# '+session_title+'\n\n'+'\n\n'.join('## '+h+'\n'+values[h] for h in READING_FIELDS))
        # Per-session progress event leaves existing per-paper progress untouched.
        put(base/'Reading Progress'/(session_id+' Progress Event.md'),frontmatter('reading-progress-event',session_id=session_id)+f'# {session_id} Progress Event\n\nPaper: {paper_link}\n\nPages / Sections (user supplied, not verified):\n'+verbatim(sections or '未提供')+'\n\nNext Reading Position:\n'+verbatim(next_position or '待确认')+f'\n\nLast Reading Date: {date_text}（用户提供的会话日期，非自动证明阅读日期。）\n\n不修改已读页数或完成状态；合并进 {paper} Reading Progress 前需用户审核。\n\n[[{session_title}]]\n')
        checksums={}
        written=[]
        # Stage outputs first; rollback newly-created files on ordinary failure.
        with tempfile.TemporaryDirectory(dir=root/'Project-Management',prefix='.import-stage-') as staging:
            staged=[]
            for i,(dest,content) in enumerate(targets.items()):
                stage=Path(staging)/str(i); stage.write_bytes(content); staged.append((stage,dest))
            try:
                for stage,dest in staged:
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    with dest.open('xb') as f: f.write(stage.read_bytes())
                    written.append(dest)
                    # Only immutable raw bytes are checked on repeated imports;
                    # derived notes are deliberately user-editable.
                    if dest==raw_path: checksums[str(dest.relative_to(root))]=hashlib.sha256(dest.read_bytes()).hexdigest()
                state['imports'][digest]={'session_id':session_id,'paper':paper,'checksums':checksums,'outputs':[str(p.relative_to(root)) for p in written]}
                manifest.parent.mkdir(parents=True,exist_ok=True)
                temp=Path(staging)/'manifest.json'; temp.write_text(json.dumps(state,indent=2,ensure_ascii=False)+'\n')
                temp.replace(manifest)
            except Exception:
                for p in reversed(written): p.unlink()
                raise
        index=base/'ChatGPT Session Index.md'
        if index.exists():
            with index.open('a',encoding='utf-8') as f: f.write(f'\n- [[{session_title}]] · {paper_link} · {completeness} · needs-review\n')
        return dict(session_id=session_id,duplicate=False,qa_count=len(pairs),completeness=completeness)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('--root',type=Path,required=True,help='Explicit research workspace, never the installed skill directory')
    p.add_argument('--paper',required=True)
    p.add_argument('--date',dest='conversation_date',required=True)
    p.add_argument('--url',default='')
    p.add_argument('--completeness',choices=['partial-transcript','complete-export'],default='partial-transcript')
    p.add_argument('--topic',action='append',dest='topics',default=[])
    p.add_argument('--sections',default='')
    p.add_argument('--next-position',default='')
    args=vars(p.parse_args())
    print(json.dumps(import_file(**args),ensure_ascii=False,indent=2))
if __name__=='__main__': main()
