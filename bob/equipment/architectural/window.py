from bob.connections.air import AirInletConnectionPoint, AirOutletConnectionPoint
from bob.connections.light import (
    LightVisibleInletConnectionPoint,
    LightVisibleOutletConnectionPoint,
)
from bob.core import S223, Equipment

_namespace = S223


class Window(Equipment):
    _class_iri = S223.Window
    indoor: AirInletConnectionPoint
    outdoor: AirOutletConnectionPoint
    naturalLightInlet: LightVisibleInletConnectionPoint
    naturalLightOutlet: LightVisibleOutletConnectionPoint


class WindowShade(Equipment):
    """A blind, shade or screen that covers a window to cut glare, light or
    solar heat.  Add connection points for a motorized shade.
    """

    _class_iri = S223.WindowShade
