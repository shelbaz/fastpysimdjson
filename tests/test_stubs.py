# The type stubs (src/fastsimdjson-stubs/__init__.pyi): mypy's stubtest compares
# them with the module, and mypy --strict checks typing_usage.py against them.
# Skipped without mypy.
import os
import shutil
import subprocess
import sys

import pytest

import fastsimdjson

pytest.importorskip("mypy")

HERE = os.path.dirname(os.path.abspath(__file__))
STUB = os.path.join(HERE, os.pardir, "src", "fastsimdjson-stubs", "__init__.pyi")


@pytest.fixture(scope="module")
def mypypath(tmp_path_factory):
    if not os.path.exists(STUB):
        pytest.skip("the stubs are not in this source tree")
    d = tmp_path_factory.mktemp("stubs")
    shutil.copy(STUB, d / "fastsimdjson.pyi")
    return str(d)


def run(mypypath, *args):
    # The subprocess checks the module that this process imported, even with a
    # relative PYTHONPATH (the subprocess runs in tests/).
    path = [os.path.dirname(os.path.abspath(fastsimdjson.__file__))]
    if os.environ.get("PYTHONPATH"):
        path.append(os.environ["PYTHONPATH"])
    env = dict(os.environ, MYPYPATH=mypypath, PYTHONPATH=os.pathsep.join(path))
    r = subprocess.run([sys.executable, "-m", *args], env=env, capture_output=True, text=True,
                       cwd=HERE)
    assert r.returncode == 0, r.stdout + r.stderr


def test_stubtest(mypypath):
    run(mypypath, "mypy.stubtest", "fastsimdjson")


def test_usage(mypypath):
    run(mypypath, "mypy", "--strict", "--no-incremental", "typing_usage.py")
