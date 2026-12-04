from ..core import (
    BOB,
    S223,
    BidirectionalConnectionPoint,
    Connection,
    ConnectionPoint,
    InletConnectionPoint,
    Medium,
    OutletConnectionPoint,
)
from ..enum import Air
from .pipe import Pipe

_namespace = BOB


class Duct(Connection):
    """A connection that carries air, such as supply, return or exhaust air
    ductwork.
    """

    _class_iri = S223.Duct


class AirConnection(Duct):
    """A duct carrying air."""

    hasMedium: Medium = Air
    _class_iri = S223.Duct


class AirConnectionPoint(ConnectionPoint):
    hasMedium: Medium = Air


class AirInletConnectionPoint(AirConnectionPoint, InletConnectionPoint):
    _class_iri = S223.InletConnectionPoint


class AirOutletConnectionPoint(AirConnectionPoint, OutletConnectionPoint):
    _class_iri = S223.OutletConnectionPoint


class AirBidirectionalConnectionPoint(AirConnectionPoint, BidirectionalConnectionPoint):
    _class_iri = S223.BidirectionalConnectionPoint


class CompressedAirConnection(Pipe):
    hasMedium = Air.CompressedAir
    _class_iri = S223.Pipe


class CompressedAirConnectionPoint(ConnectionPoint):
    hasMedium = Air.CompressedAir


class CompressedAirInletConnectionPoint(
    CompressedAirConnectionPoint, InletConnectionPoint,
):
    _class_iri = S223.InletConnectionPoint


class CompressedAirOutletConnectionPoint(
    CompressedAirConnectionPoint, OutletConnectionPoint,
):
    _class_iri = S223.OutletConnectionPoint
