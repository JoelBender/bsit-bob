from ..core import (
    BOB,
    S223,
    BidirectionalConnectionPoint,
    ConnectionPoint,
    Medium,
)

_namespace = BOB


class ThermalContactConnectionPoint(ConnectionPoint):
    """A connection point where heat passes by direct contact, such as a
    ground loop buried in the earth, rather than carried by a flowing medium.
    """

    _class_iri = BOB.ThermalContactConnectionPoint
    hasMedium: Medium = Medium.ThermalContact  # type: ignore[attr-defined]


class ThermalContactBidirectionalConnectionPoint(
    ThermalContactConnectionPoint, BidirectionalConnectionPoint,
):
    _class_iri = S223.BidirectionalConnectionPoint
