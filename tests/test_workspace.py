import importlib.util
from pathlib import Path
import pytest
spec=importlib.util.spec_from_file_location('init_workspace',Path(__file__).resolve().parents[1]/'scripts/init_workspace.py')
init=importlib.util.module_from_spec(spec);spec.loader.exec_module(init)

def test_initialize_does_not_replace_existing_workspace(tmp_path):
    init.initialize(tmp_path)
    note=tmp_path/'Obsidian-Vault/00 Dashboard/Research Dashboard.md'
    note.write_text('User notes')
    with pytest.raises(FileExistsError):init.initialize(tmp_path)
    assert note.read_text()=='User notes'

def test_symlink_escape_rejected(tmp_path):
    outside=tmp_path/'outside';outside.mkdir()
    root=tmp_path/'project';root.mkdir()
    (root/'Obsidian-Vault').symlink_to(outside,target_is_directory=True)
    with pytest.raises(ValueError):init.initialize(root)
    assert not list(outside.iterdir())
