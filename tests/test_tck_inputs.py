import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from tck_inputs import find_tcks


def touch(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').close()


def test_standard_layout_reads_tcks_folder(tmp_path):
    touch(str(tmp_path / 'tcks' / 'a.tck'))
    touch(str(tmp_path / 'tcks' / 'b.tck'))
    found = find_tcks(str(tmp_path / 'tcks'))
    assert [os.path.basename(f) for f in found] == ['a.tck', 'b.tck']


def test_loose_layout_reads_bundles_next_to_missing_tcks_folder(tmp_path):
    # older datasets: bundles at the top of the dataset, no tcks/ folder
    touch(str(tmp_path / 'b.tck'))
    touch(str(tmp_path / 'a.tck'))
    found = find_tcks(str(tmp_path / 'tcks'))
    assert [os.path.basename(f) for f in found] == ['a.tck', 'b.tck']


def test_standard_layout_wins_over_loose_copies(tmp_path):
    touch(str(tmp_path / 'tcks' / 'a.tck'))
    touch(str(tmp_path / 'a.tck'))
    found = find_tcks(str(tmp_path / 'tcks'))
    assert found == [str(tmp_path / 'tcks' / 'a.tck')]


def test_no_bundles_is_an_error(tmp_path):
    with pytest.raises(SystemExit):
        find_tcks(str(tmp_path / 'tcks'))
