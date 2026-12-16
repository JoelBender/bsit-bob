from ...connections.electricity import (
    ElectricalInletConnectionPoint,
    ElectricalOutletConnectionPoint,
)
from ...core import (
    BOB,
    S223,
    URIRef,
)
from . import _ElectricalEquipment

_namespace = BOB


class ElectricityBreaker(_ElectricalEquipment):
    """A circuit breaker: a switch that opens by itself to cut the circuit
    when the current is too high.
    """

    _class_iri: URIRef = S223.ElectricityBreaker
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
            "electricalOutlet": ElectricalOutletConnectionPoint,
        },
    }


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
