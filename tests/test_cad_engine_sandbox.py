"""Sandbox rules for user code run by CADEngine.execute_code."""

import pytest

from src.cad_engine import CADEngine


@pytest.fixture
def engine(tmp_path):
    return CADEngine(workspace=tmp_path)


def test_build123d_star_import_is_allowed(engine):
    result = engine.execute_code("from build123d import *\nresult = Box(20, 30, 10)", "box")

    assert result["success"], result["error"]
    assert result["geometry"] is not None


def test_math_and_numpy_imports_are_allowed(engine):
    code = "import math\nimport numpy as np\nfrom build123d import Box\nresult = Box(math.pi, float(np.float64(2)), 1)"

    result = engine.execute_code(code, "params")

    assert result["success"], result["error"]


@pytest.mark.parametrize("code", ["import os", "import subprocess", "from pathlib import Path"])
def test_other_imports_are_blocked(engine, code):
    result = engine.execute_code(code + "\nresult = None", "bad")

    assert not result["success"]
