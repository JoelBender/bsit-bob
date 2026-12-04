"""Kitchen appliances."""

from rdflib import URIRef

from ...connections.electricity import ElectricalInletConnectionPoint
from ...core import BOB, S223
from ..electricity import _ElectricalEquipment

_namespace = BOB


class ElectricOven(_ElectricalEquipment):
    """An oven that cooks food with electric heat."""

    _class_iri: URIRef = S223.ElectricOven
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }
