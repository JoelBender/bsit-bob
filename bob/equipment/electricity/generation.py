from rdflib import URIRef

from ...connections.electricity import (
    Electricity_DCBidirectionalConnectionPoint,
    ElectricalOutletConnectionPoint,
)
from ...core import BOB, S223
from . import _ElectricalEquipment

_namespace = BOB


class Battery(_ElectricalEquipment):
    """Equipment that stores electricity as chemical energy, taking DC power
    in while it charges and giving it out while it discharges.
    """

    _class_iri: URIRef = S223.Battery
    _template = {"cp": {"electricalTerminal": Electricity_DCBidirectionalConnectionPoint}}


class Generator(_ElectricalEquipment):
    """Equipment that turns mechanical energy, usually from an engine or a
    turbine, into electricity.
    """

    _class_iri: URIRef = S223.Generator
    _template = {"cp": {"electricalOutlet": ElectricalOutletConnectionPoint}}
