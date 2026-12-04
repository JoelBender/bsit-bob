import logging
import os
import re
import sys
from pathlib import Path

import pytest

from bob.core import clear, data_graph, dump, schema_graph

from .header import ttl_test_header

print("======================", sys.path)


_log = logging.getLogger(__name__)


def pytest_addoption(parser):
    group = parser.getgroup("bob")
    group.addoption(
        "--ttl",
        action="store_true",
        help="write each test's data graph, and the session's schema graph, as Turtle",
    )
    group.addoption(
        "--ttl-dir",
        default="tests/ttl",
        metavar="DIR",
        help="directory for --ttl output, relative to the rootdir (default: tests/ttl)",
    )


def _ttl_dir(config) -> Path | None:
    """The --ttl output directory, created if needed, or None without --ttl."""
    if not config.getoption("ttl"):
        return None
    out = config.rootpath / config.getoption("ttl_dir")
    out.mkdir(parents=True, exist_ok=True)
    return out


@pytest.fixture(autouse=True)
def run_before_and_after_tests(request, tmpdir):
    """Be sure to clear graph after each test"""
    # Setup: fill with any logic you want

    yield  # this is where the testing happens

    out = _ttl_dir(request.config)
    if out is not None and len(data_graph):
        stem = f"{request.node.path.stem}.{re.sub(r'[^A-Za-z0-9_.-]', '_', request.node.name)}"
        dump(data_graph, filename=str(out / f"{stem}.ttl"), header=ttl_test_header(stem))

    clear()


def pytest_sessionfinish(session):
    out = _ttl_dir(session.config)
    if out is not None:
        dump(schema_graph, filename=str(out / "schema.ttl"))


@pytest.fixture(scope="session")
def bob_fixture(request):
    _log.debug("bob_fixture")

    params = {}
    params["nonconforming_samples_directory"] = os.path.join(
        os.getcwd(), "samples", "nonconforming",
    )
    params["conforming_samples_directory"] = os.path.join(
        os.getcwd(), "samples", "conforming",
    )
    params["samples_ttl_directory"] = os.path.join(
        os.getcwd(), "samples", "nonconforming", "ttl",
    )
    params["g36_directory"] = os.path.join(os.getcwd(), "G36")
    params["g36_ttl_directory"] = os.path.join(os.getcwd(), "G36", "ttl")
    params["root_directory"] = os.path.join(os.getcwd())
    return params
    # teardown
