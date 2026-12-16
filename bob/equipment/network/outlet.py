"""Network and signal outlets: wall jacks and similar equipment that pass a
signal from the building's cabling through to a device.
"""

from rdflib import URIRef

from ...connections.network import (
    EthernetInletConnectionPoint,
    EthernetOutletConnectionPoint,
    FiberEthernetInletConnectionPoint,
    FiberEthernetOutletConnectionPoint,
    RFInletConnectionPoint,
    RFOutletConnectionPoint,
    USBInletConnectionPoint,
    USBOutletConnectionPoint,
)
from ...core import BOB, S223, Equipment
from ...template import configure_relations, template_update

_namespace = BOB


class _SignalOutlet(Equipment):
    """Shared set-up for signal outlets: one inlet from the cabling and an
    outlet for the device, paired so the signal passes through.  Subclasses
    set the connection point types, and so the medium.
    """

    _class_iri: URIRef | None = None

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self.signalOutlet.paired_to(self.signalInlet)  # type: ignore[attr-defined]


class WiredEthernetOutlet(_SignalOutlet):
    """A wall jack for wired Ethernet."""

    _class_iri: URIRef = S223.WiredEthernetOutlet
    signalInlet: EthernetInletConnectionPoint
    signalOutlet: EthernetOutletConnectionPoint


class FiberEthernetOutlet(_SignalOutlet):
    """A wall jack for Ethernet over optical fiber."""

    _class_iri: URIRef = S223.FiberEthernetOutlet
    signalInlet: FiberEthernetInletConnectionPoint
    signalOutlet: FiberEthernetOutletConnectionPoint


class USBOutlet(_SignalOutlet):
    """A wall or panel jack for USB."""

    _class_iri: URIRef = S223.USBOutlet
    signalInlet: USBInletConnectionPoint
    signalOutlet: USBOutletConnectionPoint


class RFOutlet(_SignalOutlet):
    """A wall jack for radio-frequency signals, such as a coaxial outlet for
    an antenna or cable TV.
    """

    _class_iri: URIRef = S223.RFOutlet
    signalInlet: RFInletConnectionPoint
    signalOutlet: RFOutletConnectionPoint
