"""The I-ADOPT ozone example in examples/iadopt-ozone runs and its files are valid."""

import subprocess
import sys
from pathlib import Path

import pytest

from fair_mappings_schema.parsing import load_mapping
from fair_mappings_schema.validation import validate_instance

EXAMPLE_DIR = Path(__file__).parent.parent / "examples" / "iadopt-ozone"


def test_transform_turns_a_into_b():
    """check.py validates A and B, runs the specification on A and compares with B."""
    run = subprocess.run([sys.executable, str(EXAMPLE_DIR / "check.py")], capture_output=True, text=True)
    assert run.returncode == 0, run.stdout + run.stderr
    assert "transform(A) == B" in run.stdout


def test_specification_as_fair_mappings_metadata():
    data = load_mapping(EXAMPLE_DIR / "vcp127-to-vdp127.transformation.yaml", mapping_type="linkml_map")
    assert data["creator"][0]["orcid"] == "0000-0002-7356-1779"
    assert data["subject_source"] == {
        "id": "http://example.org/iadopt/schema/vcp127", "name": "iadopt_vcp127", "version": "0.1.0",
    }
    assert validate_instance(data) == []


@pytest.mark.parametrize("name", ["ozone-variables.sssom.tsv", "iadopt-patterns.sssom.tsv"])
def test_sssom_sets_as_fair_mappings_metadata(name):
    data = load_mapping(EXAMPLE_DIR / name, mapping_type="sssom")
    assert data["type"] == "sssom"
    assert validate_instance(data) == []
