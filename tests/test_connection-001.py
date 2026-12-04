from pathlib import Path

from bob import core
from bob.core import (
    Connection,
    Equipment,
    InletConnectionPoint,
    bind_model_namespace,
)
from bob.enum import Air

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")

core.INCLUDE_INVERSE = True


def test_connect_to(bob_fixture):
    d1 = Equipment(label="d1")

    cp1 = InletConnectionPoint(d1, hasMedium=Air)

    c = Connection(hasMedium=Air)
    c >> cp1
