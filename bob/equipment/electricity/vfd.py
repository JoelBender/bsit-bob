from rdflib import URIRef

from ...connections.electricity import (
    ElectricalInletConnectionPoint,
    ElectricalOutletConnectionPoint,
)
from ...core import BOB, S223
from . import _ElectricalEquipment

# namespace
_namespace = BOB


vfd_template = {
    "cp": {
        "electricalInlet": ElectricalInletConnectionPoint,
        "electricalOutlet": ElectricalOutletConnectionPoint,
    },
    "properties": {},
}


class VariableFrequencyDrive(_ElectricalEquipment):
    """A drive that sets a motor's speed by changing the frequency and
    voltage of the electricity it supplies to it.
    """

    _class_iri: URIRef = S223.VariableFrequencyDrive
    _template = vfd_template
