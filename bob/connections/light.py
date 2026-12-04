from ..core import (
    BOB,
    S223,
    Connection,
    ConnectionPoint,
    InletConnectionPoint,
    Medium,
    OutletConnectionPoint,
)
from ..enum import Light

_namespace = BOB


# === Light
class LightConnectionPoint(ConnectionPoint):
    hasMedium: Medium = Light


class LightInletConnectionPoint(LightConnectionPoint, InletConnectionPoint):
    pass


class LightOutletConnectionPoint(LightConnectionPoint, OutletConnectionPoint):
    _class_iri = S223.OutletConnectionPoint


class LightVisibleConnection(Connection):
    hasMedium = Light.Visible
    _class_iri = S223.Connection


class LightVisibleConnectionPoint(ConnectionPoint):
    hasMedium = Light.Visible


class LightVisibleInletConnectionPoint(
    LightVisibleConnectionPoint, InletConnectionPoint,
):
    _class_iri = S223.InletConnectionPoint


class LightVisibleOutletConnectionPoint(
    LightVisibleConnectionPoint, OutletConnectionPoint,
):
    _class_iri = S223.OutletConnectionPoint


class LightInfraredConnectionPoint(ConnectionPoint):
    """Infrared light, such as the radiant heat given off by a heater."""

    hasMedium = Light.Infrared  # type: ignore[attr-defined]


class LightInfraredInletConnectionPoint(
    LightInfraredConnectionPoint, InletConnectionPoint,
):
    _class_iri = S223.InletConnectionPoint


class LightInfraredOutletConnectionPoint(
    LightInfraredConnectionPoint, OutletConnectionPoint,
):
    _class_iri = S223.OutletConnectionPoint
