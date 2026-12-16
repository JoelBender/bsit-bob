from rdflib import URIRef

from ...connections.electricity import ElectricalInletConnectionPoint
from ...core import BOB, S223
from . import _ElectricalEquipment

_namespace = BOB


class Motor(_ElectricalEquipment):
    """Equipment that turns electricity into rotating motion, such as the
    motor that drives a fan or a pump.
    """

    _class_iri: URIRef = S223.Motor
    _template = {"cp": {"electricalInlet": ElectricalInletConnectionPoint}}
