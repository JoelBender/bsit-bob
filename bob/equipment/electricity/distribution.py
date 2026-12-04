from typing import Dict

from rdflib import Literal

from bob.properties import ElectricPowerkW

from ...connections.electricity import (
    ElectricalInletConnectionPoint,
    ElectricalOutletConnectionPoint,
)
from ...core import (
    BOB,
    S223,
    Equipment,
    URIRef,
)
from . import _ElectricalEquipment

_namespace = BOB


class Transformer(Equipment):
    _class_iri = S223.ElectricEnergyTransformer
    hasPower: ElectricPowerkW
    label: Literal  # Explicit type annotation for mypy

    def __init__(self, config: dict = {}, **kwargs):
        kwargs = {**config.get("params", {}), **kwargs}
        _electricalInlet = kwargs.pop("electricalInlet")
        _electricalOutlet = kwargs.pop("electricalOutlet")

        super().__init__(**kwargs)

        self.electricalInlet = _electricalInlet(
            self, label=f"{self.label}.electricalInlet",
        )
        self.electricalOutlet = _electricalOutlet(
            self, label=f"{self.label}.electricalOutlet",
        )

class CircuitBreaker(Equipment):
    _class_iri = S223.ElectricBreaker
    # electricalInlet: ElectricalInletConnectionPoint
    # electricalOutlet: ElectricalOutletConnectionPoint


    def __init__(self, config: dict = {}, **kwargs):
        kwargs = {**config.get("params", {}), **kwargs}
        super().__init__(**kwargs)


class ElectricityOutlet(_ElectricalEquipment):
    """A receptacle that a plug fits into, to power the equipment plugged
    into it.  It has one inlet from the circuit and an outlet for the plug;
    use a template for receptacles with more than one outlet.
    """

    _class_iri: URIRef = S223.ElectricityOutlet
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
            "electricalOutlet": ElectricalOutletConnectionPoint,
        },
    }
