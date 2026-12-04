"""Laundry appliances."""

from rdflib import URIRef

from ...connections.electricity import ElectricalInletConnectionPoint
from ...connections.liquid import (
    WaterInletConnectionPoint,
    WaterOutletConnectionPoint,
)
from ...core import BOB, S223
from ..electricity import _ElectricalEquipment

_namespace = BOB


class ClothesWasher(_ElectricalEquipment):
    """An appliance that washes clothes, taking in clean water and draining
    the used water.
    """

    _class_iri: URIRef = S223.ClothesWasher
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
            "waterInlet": WaterInletConnectionPoint,
            "waterOutlet": WaterOutletConnectionPoint,
        },
    }


class ElectricClothesDryer(_ElectricalEquipment):
    """An appliance that dries clothes with electric heat."""

    _class_iri: URIRef = S223.ElectricClothesDryer
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }
