"""Equipment that moves people between floors."""

from rdflib import URIRef

from ...connections.electricity import ElectricalInletConnectionPoint
from ...core import BOB, S223
from ..electricity import _ElectricalEquipment

_namespace = BOB


class Elevator(_ElectricalEquipment):
    """A car that carries people or goods between the floors of a building."""

    _class_iri: URIRef = S223.Elevator
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }


class Escalator(_ElectricalEquipment):
    """A moving staircase that carries people between floors."""

    _class_iri: URIRef = S223.Escalator
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }
