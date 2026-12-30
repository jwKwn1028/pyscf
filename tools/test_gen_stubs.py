'''Tests for the lost-type warning of "gen_stubs.py check". They need neither a compiled
PySCF nor any calculation:

    python3 -m pytest tools/test_gen_stubs.py
'''

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import gen_stubs
import pytest


def test_reports_a_return_type_that_became_incomplete():
    old = 'def make_h1(mol: Mole) -> _Array: ...'
    new = 'def make_h1(mol: Mole) -> Incomplete: ...'
    assert gen_stubs.lost_types(old, new) == ['make_h1(): _Array -> Incomplete']


def test_reports_one_lost_item_of_a_tuple():
    old = 'def get_jk() -> tuple[_Array, _Array]: ...'
    new = 'def get_jk() -> tuple[_Array, Incomplete]: ...'
    assert gen_stubs.lost_types(old, new) == ['get_jk(): tuple[_Array, _Array] -> tuple[_Array, Incomplete]']


def test_reports_a_partly_known_type_that_became_incomplete():
    old = 'def kernel() -> tuple[Incomplete, _Array, Incomplete]: ...'
    new = 'def kernel() -> Incomplete: ...'
    assert gen_stubs.lost_types(old, new) == ['kernel(): tuple[Incomplete, _Array, Incomplete] -> Incomplete']


def test_names_the_class_of_a_lost_attribute():
    old = 'class SCF:\n    e_tot: float'
    new = 'class SCF:\n    e_tot: Incomplete'
    assert gen_stubs.lost_types(old, new) == ['SCF.e_tot: float -> Incomplete']


def test_reports_a_lost_parameter_type():
    old = 'class SCF:\n    def scf(self, *, dm0: _Array | None = ...) -> float: ...'
    new = 'class SCF:\n    def scf(self, *, dm0: Incomplete | None = ...) -> float: ...'
    assert gen_stubs.lost_types(old, new) == ['SCF.scf(dm0): _Array | None -> Incomplete | None']


def test_ignores_gained_changed_and_removed_types():
    old = 'a: Incomplete\nb: int\ndef gone() -> float: ...'
    new = 'a: float\nb: str'
    assert gen_stubs.lost_types(old, new) == []


def test_compares_each_overload_with_its_own_earlier_version():
    old = '@overload\ndef M(a: None) -> Mole: ...\n@overload\ndef M(a: int) -> Cell: ...'
    new = '@overload\ndef M(a: None) -> Mole: ...\n@overload\ndef M(a: int) -> Incomplete: ...'
    assert gen_stubs.lost_types(old, new) == ['M(): Cell -> Incomplete']


def git(repo, *args):
    subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', *args],
                   cwd=repo, check=True, capture_output=True)


@pytest.fixture
def committed(tmp_path):
    '''A repository with one committed stub: returns (repository, stub package).'''
    stubs = tmp_path / 'typings' / 'pyscf-stubs'
    (stubs / 'scf').mkdir(parents=True)
    (stubs / 'scf' / 'hf.pyi').write_text('def energy() -> float: ...\n')
    git(tmp_path, 'init')
    git(tmp_path, 'add', '.')
    git(tmp_path, 'commit', '-m', 'stubs')
    return tmp_path, stubs


def test_warns_about_types_lost_since_the_last_commit(committed, tmp_path, capsys):
    repo, stubs = committed
    (stubs / 'scf' / 'hf.pyi').write_text('def energy() -> Incomplete: ...\n')
    report = tmp_path / 'lost.txt'
    gen_stubs.compare_with_commit(stubs, report, repo)
    assert report.read_text() == 'scf/hf.pyi: energy(): float -> Incomplete\n'
    printed = capsys.readouterr().out
    assert 'WARNING' in printed
    assert 'scf/hf.pyi: energy(): float -> Incomplete' in printed


def test_does_not_warn_when_nothing_was_lost(committed, tmp_path, capsys):
    repo, stubs = committed
    (stubs / 'scf' / 'new.pyi').write_text('def f() -> Incomplete: ...\n')
    report = tmp_path / 'lost.txt'
    gen_stubs.compare_with_commit(stubs, report, repo)
    assert report.read_text() == ''
    assert 'WARNING' not in capsys.readouterr().out


def test_carries_on_when_no_stubs_are_committed(tmp_path, capsys):
    stubs = tmp_path / 'stubs'
    stubs.mkdir()
    git(tmp_path, 'init')
    gen_stubs.compare_with_commit(stubs, tmp_path / 'lost.txt', tmp_path)
    assert 'skipped' in capsys.readouterr().out


def test_does_not_count_a_module_that_was_removed(committed, tmp_path, capsys):
    repo, stubs = committed
    (stubs / 'scf' / 'hf.pyi').unlink()
    gen_stubs.compare_with_commit(stubs, tmp_path / 'lost.txt', repo)
    assert 'WARNING' not in capsys.readouterr().out


def test_prints_the_start_of_a_long_list_and_saves_all_of_it(committed, tmp_path, capsys):
    repo, stubs = committed
    names = [f'f{i}' for i in range(23)]
    (stubs / 'scf' / 'hf.pyi').write_text(''.join(f'def {n}() -> int: ...\n' for n in names))
    git(repo, 'commit', '-am', 'more')
    (stubs / 'scf' / 'hf.pyi').write_text(''.join(f'def {n}() -> Incomplete: ...\n' for n in names))
    report = tmp_path / 'lost.txt'
    gen_stubs.compare_with_commit(stubs, report, repo)
    assert len(report.read_text().splitlines()) == 23
    printed = capsys.readouterr().out
    assert 'f19()' in printed
    assert 'f20()' not in printed
    assert '3 more' in printed
