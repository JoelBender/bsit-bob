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
