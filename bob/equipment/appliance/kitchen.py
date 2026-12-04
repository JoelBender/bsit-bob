"""Kitchen appliances."""

from rdflib import URIRef

from ...connections.electricity import ElectricalInletConnectionPoint
from ...connections.liquid import (
    WaterInletConnectionPoint,
    WaterOutletConnectionPoint,
)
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


class MicrowaveOven(ElectricOven):
    """An electric oven that cooks food with microwaves."""

    _class_iri: URIRef = S223.MicrowaveOven


class ElectricCooktop(_ElectricalEquipment):
    """A cooking surface with electric burners or induction zones."""

    _class_iri: URIRef = S223.ElectricCooktop
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }


class Refrigerator(_ElectricalEquipment):
    """An appliance that keeps food cold, above freezing."""

    _class_iri: URIRef = S223.Refrigerator
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }


class Freezer(_ElectricalEquipment):
    """An appliance that keeps food frozen."""

    _class_iri: URIRef = S223.Freezer
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }


class IceMaker(_ElectricalEquipment):
    """An appliance that freezes the water it takes in into ice."""

    _class_iri: URIRef = S223.IceMaker
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
            "waterInlet": WaterInletConnectionPoint,
        },
    }


class Dishwasher(_ElectricalEquipment):
    """An appliance that washes dishes, taking in clean water and draining
    the used water.
    """

    _class_iri: URIRef = S223.Dishwasher
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
            "waterInlet": WaterInletConnectionPoint,
            "waterOutlet": WaterOutletConnectionPoint,
        },
    }


class CoffeeMaker(_ElectricalEquipment):
    """An appliance that brews coffee."""

    _class_iri: URIRef = S223.CoffeeMaker
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }


class ElectricWaterDispenser(_ElectricalEquipment):
    """An appliance that serves drinking water, often chilled or heated."""

    _class_iri: URIRef = S223.ElectricWaterDispenser
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
            "waterInlet": WaterInletConnectionPoint,
        },
    }
