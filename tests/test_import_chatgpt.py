"""Synthetic fixtures only: tests use isolated temporary project roots."""
import importlib.util
import json
from pathlib import Path
import pytest
spec=importlib.util.spec_from_file_location('import_chatgpt',Path(__file__).resolve().parents[1]/'scripts/import_chatgpt.py')
module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)

@pytest.fixture
def project(tmp_path):
    inbox=tmp_path/'Obsidian-Vault/10 ChatGPT Research Sessions/Import Inbox'; inbox.mkdir(parents=True)
    return tmp_path,inbox

def run(root,path,**kw):
    return module.import_file(path,root=root,paper='Synthetic Test Paper',conversation_date='2026-10-27',**kw)

def test_idempotent_raw_order_and_editable_notes(project):
    root,inbox=project; raw=b'User: What is BV?\nAssistant: Synthetic answer only.\nUser: Why?\nAssistant: Check assumptions.\n'
    source=inbox/'sample.txt'; source.write_bytes(raw)
    first=run(root,source); assert first['qa_count']==2
    archive=root/'Obsidian-Vault/10 ChatGPT Research Sessions/Conversation Archives'
    assert (archive/(first['session_id']+'.raw.txt')).read_bytes()==raw
    assert 'partial-transcript' in (archive/(first['session_id']+'.md')).read_text()
    qa=next((root/'Obsidian-Vault/10 ChatGPT Research Sessions/Questions and Answers').glob('*.md'))
    qa.write_text(qa.read_text()+'\nUser review annotation.\n')
    second=run(root,source); assert second['duplicate']; assert len(list(archive.glob('*.md')))==1
    assert 'User review annotation.' in qa.read_text()

def test_explicit_json_preserves_roles_and_qas(project):
    root,inbox=project; source=inbox/'sample.json'
    source.write_text(json.dumps({'messages':[{'role':'user','content':'Synthetic Q'},{'role':'assistant','content':'Synthetic A'}]}))
    record=run(root,source,completeness='complete-export',sections='Synthetic section',topics=['Synthetic Topic'])
    assert record['qa_count']==1
    progress=next((root/'Obsidian-Vault/10 ChatGPT Research Sessions/Reading Progress').glob('*.md')).read_text()
    assert '不修改已读页数' in progress
    assert '"to-learn"' in (root/'Obsidian-Vault/03 Concepts/Imported Topics/Synthetic Topic.md').read_text()

@pytest.mark.parametrize('extension,text',[('.html','<p>x</p>'),('.pdf','not pdf'),('.json','{"mapping":{}}'),('.json','[{"role":"user","content":["image"]}]'),('.txt','')])
def test_unsupported_inputs_fail_without_archive(project,extension,text):
    root,inbox=project; source=inbox/('bad'+extension); source.write_text(text)
    with pytest.raises(ValueError): run(root,source)
    assert not (root/'Obsidian-Vault/10 ChatGPT Research Sessions/Conversation Archives').exists()

def test_scope_and_title_escape_rejected(project):
    root,inbox=project; source=inbox/'sample.txt'; source.write_text('Synthetic')
    with pytest.raises(ValueError): run(root,source,topics=['../../escape'])
    with pytest.raises(ValueError): module.contained(root/'../outside',root)

def test_raw_mutation_detected(project):
    root,inbox=project; source=inbox/'sample.txt'; source.write_text('Synthetic original')
    first=run(root,source)
    raw=next((root/'Obsidian-Vault/10 ChatGPT Research Sessions/Conversation Archives').glob('*.raw.txt'))
    raw.write_text('changed')
    with pytest.raises(RuntimeError): run(root,source)

def test_opaque_text_does_not_invent_questions(project):
    root,inbox=project; source=inbox/'plain.md'; source.write_text('Only partial text, no roles.')
    assert run(root,source)['qa_count']==0

def test_missing_derived_note_detected(project):
    root,inbox=project; source=inbox/'sample.txt'; source.write_text('User: Synthetic?\nAssistant: Synthetic.')
    run(root,source)
    note=next((root/'Obsidian-Vault/10 ChatGPT Research Sessions/Questions and Answers').glob('*.md'))
    note.unlink()
    with pytest.raises(RuntimeError): run(root,source)


def test_management_symlink_cannot_write_outside_root(project):
    root,inbox=project
    outside=root.parent/'external-management';outside.mkdir()
    (root/'Project-Management').symlink_to(outside,target_is_directory=True)
    source=inbox/'sample.txt';source.write_text('Synthetic transcript')
    with pytest.raises(ValueError):run(root,source)
    assert not list(outside.iterdir())
