from rdflib import URIRef

from ...connections.electricity import (
    Electricity_ACInletConnectionPoint,
    Electricity_ACOutletConnectionPoint,
    Electricity_DCInletConnectionPoint,
    Electricity_DCOutletConnectionPoint,
    ElectricalInletConnectionPoint,
    ElectricalOutletConnectionPoint,
)
from ...core import BOB, S223
from ...properties import ElectricPowerkW
from . import _ElectricalEquipment

_namespace = BOB


class ElectricEnergyConverter(_ElectricalEquipment):
    """Equipment that changes electricity from one form to another, such as
    AC to DC, or one voltage to another.  The subclasses name the forms.
    """

    _class_iri: URIRef = S223.ElectricEnergyConverter
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
            "electricalOutlet": ElectricalOutletConnectionPoint,
        },
    }


class ElectricEnergyDCDCConverter(ElectricEnergyConverter):
    """A converter that changes DC electricity from one voltage to another."""

    _class_iri: URIRef = S223.ElectricEnergyDCDCConverter
    _template = {
        "cp": {
            "electricalInlet": Electricity_DCInletConnectionPoint,
            "electricalOutlet": Electricity_DCOutletConnectionPoint,
        },
    }


class ElectricEnergyInverter(ElectricEnergyConverter):
    """A converter that turns DC electricity into AC, such as the inverter
    on a solar array or a battery.
    """

    _class_iri: URIRef = S223.ElectricEnergyInverter
    _template = {
        "cp": {
            "electricalInlet": Electricity_DCInletConnectionPoint,
            "electricalOutlet": Electricity_ACOutletConnectionPoint,
        },
    }


class ElectricEnergyTransformer(ElectricEnergyConverter):
    """A converter that changes AC electricity from one voltage to another.

    The connection points default to AC of any voltage; pass the specific
    classes for the two sides, e.g.
    ``electricalInlet=Electricity_480VLL_3Ph_60HzInletConnectionPoint``.
    """

    _class_iri: URIRef = S223.ElectricEnergyTransformer
    _template = {
        "cp": {
            "electricalInlet": Electricity_ACInletConnectionPoint,
            "electricalOutlet": Electricity_ACOutletConnectionPoint,
        },
    }
    hasPower: ElectricPowerkW
