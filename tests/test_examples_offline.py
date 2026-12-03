import importlib.util
from pathlib import Path

PY_EXAMPLES = Path(__file__).resolve().parents[1] / "python" / "examples"

def test_example_create_project_runs(mock_client):
    path = PY_EXAMPLES / "create_project.py"
    spec = importlib.util.spec_from_file_location("ex_create_project", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)

def test_example_fea_2d_plate_runs(mock_client):
    path = PY_EXAMPLES / "fea_2d_plate.py"
    spec = importlib.util.spec_from_file_location("ex_fea_2d_plate", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)

def test_example_fea_2d_panel_runs(mock_client):
    path = PY_EXAMPLES / "fea_2d_panel.py"
    spec = importlib.util.spec_from_file_location("ex_fea_2d_panel", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)
