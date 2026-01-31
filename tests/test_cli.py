import os
import json
import pytest
from unittest.mock import patch
import sys
from field_calc.cli import main, CHARGES_FILE


@pytest.fixture
def clean_charges_file():
    if os.path.exists(CHARGES_FILE):
        os.remove(CHARGES_FILE)
    yield
    if os.path.exists(CHARGES_FILE):
        os.remove(CHARGES_FILE)


def test_add_and_list(clean_charges_file, capsys):
    test_args = ["field-calc", "add", "1e-9", "0", "0", "0"]
    with patch.object(sys, 'argv', test_args):
        main()

    captured = capsys.readouterr()
    assert "Added charge" in captured.out

    with open(CHARGES_FILE, 'r') as f:
        data = json.load(f)
        assert len(data) == 1
        assert data[0]['q'] == 1e-9

    test_args_list = ["field-calc", "list"]
    with patch.object(sys, 'argv', test_args_list):
        main()
    captured = capsys.readouterr()
    assert "q= 1.000e-09" in captured.out


def test_calc(clean_charges_file, capsys):
    # Add a charge
    with open(CHARGES_FILE, 'w') as f:
        json.dump([{'q': 1e-9, 'x': 0, 'y': 0, 'z': 0}], f)

    test_args = ["field-calc", "calc", "1", "0", "0"]
    with patch.object(sys, 'argv', test_args):
        main()

    captured = capsys.readouterr()
    assert "Electric Field Magnitude" in captured.out
    assert "Electric Potential" in captured.out


def test_clear(clean_charges_file, capsys):
    with open(CHARGES_FILE, 'w') as f:
        json.dump([{'q': 1e-9, 'x': 0, 'y': 0, 'z': 0}], f)

    test_args = ["field-calc", "clear"]
    with patch.object(sys, 'argv', test_args):
        main()

    assert not os.path.exists(CHARGES_FILE)
