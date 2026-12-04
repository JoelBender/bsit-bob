from rdflib import URIRef

from ...connections.electricity import (
    ElectricalInletConnectionPoint,
    ElectricalOutletConnectionPoint,
)
from ...core import BOB, S223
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
