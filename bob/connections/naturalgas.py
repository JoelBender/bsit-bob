from ..core import (
    BOB,
    S223,
    ConnectionPoint,
    InletConnectionPoint,
    Medium,
    OutletConnectionPoint,
)
from ..enum import NaturalGas
from .pipe import Pipe

_namespace = BOB


class NaturalGasConnection(Pipe):
    hasMedium: Medium = NaturalGas
    _class_iri = S223.Pipe


class NaturalGasConnectionPoint(ConnectionPoint):
    hasMedium: Medium = NaturalGas


class NaturalGasInletConnectionPoint(InletConnectionPoint, NaturalGasConnectionPoint):
    _class_iri = S223.InletConnectionPoint


class NaturalGasOutletConnectionPoint(OutletConnectionPoint, NaturalGasConnectionPoint):
    _class_iri = S223.OutletConnectionPoint
