"""Computers and office machines."""

from rdflib import URIRef

from ...connections.electricity import ElectricalInletConnectionPoint
from ...core import BOB, S223
from ..electricity import _ElectricalEquipment

_namespace = BOB


class Computer(_ElectricalEquipment):
    """A computer of any kind, powered by electricity."""

    _class_iri: URIRef = S223.Computer
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }


class PersonalComputer(Computer):
    """A computer used by one person at a time, such as a desktop or laptop."""

    _class_iri: URIRef = S223.PersonalComputer


class ServerComputer(Computer):
    """A computer that provides services to other computers over a network,
    usually installed in a rack.
    """

    _class_iri: URIRef = S223.ServerComputer
