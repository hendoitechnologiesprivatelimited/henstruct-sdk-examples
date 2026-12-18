import importlib.util
from pathlib import Path

PY_EXAMPLES = Path(__file__).resolve().parents[1] / "python" / "examples"

def test_example_capabilities_runs(mock_client):
    path = PY_EXAMPLES / "capabilities.py"
    spec = importlib.util.spec_from_file_location("ex_capabilities", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)

def test_example_setup_runs(mock_client):
    path = PY_EXAMPLES / "setup.py"
    spec = importlib.util.spec_from_file_location("ex_setup", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)

def test_example_solve_runs(mock_client):
    path = PY_EXAMPLES / "solve.py"
    spec = importlib.util.spec_from_file_location("ex_solve", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)
