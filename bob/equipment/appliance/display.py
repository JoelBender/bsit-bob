"""Electronic displays."""

from rdflib import URIRef

from ...connections.electricity import ElectricalInletConnectionPoint
from ...connections.network import SignalInletConnectionPoint
from ...core import BOB, S223
from ..electricity import _ElectricalEquipment

_namespace = BOB


class ElectronicDisplay(_ElectricalEquipment):
    """A screen that shows the picture carried by the signal it takes in."""

    _class_iri: URIRef = S223.ElectronicDisplay
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
            "signalInlet": SignalInletConnectionPoint,
        },
    }


class Monitor(ElectronicDisplay):
    """A display that shows the output of a computer."""

    _class_iri: URIRef = S223.Monitor


class Television(ElectronicDisplay):
    """A display for watching broadcast or streamed programs."""

    _class_iri: URIRef = S223.Television
