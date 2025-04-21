from pathlib import Path
from utils import run_module, TemporaryTemplatedPath


def test_client_initialization(caplog):
    with caplog.at_level(1):
        with TemporaryTemplatedPath(Path(__file__).resolve().parent / Path("data/hell5.zip"), Path.cwd() / "package") as package_path:
            run_module(package_path)
            assert "" in caplog.text
