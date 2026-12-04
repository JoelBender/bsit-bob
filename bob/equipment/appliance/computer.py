"""Computers and office machines."""

from rdflib import URIRef

from ...connections.electricity import ElectricalInletConnectionPoint
from ...core import BOB, S223
from ..electricity import _ElectricalEquipment

_namespace = BOB


class Computer(_ElectricalEquipment):
    """A computer of any kind, powered by electricity."""

    _class_iri: URIRef = S223.Computer
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }
