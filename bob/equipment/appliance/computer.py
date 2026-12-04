"""Computers and office machines."""

from rdflib import URIRef

from ...connections.electricity import ElectricalInletConnectionPoint
from ...connections.network import EthernetInletConnectionPoint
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


class ComputerPrinter(_ElectricalEquipment):
    """A printer that prints what computers send it.  The data inlet is
    wired Ethernet by default; pass another signal connection point class to
    change it.
    """

    _class_iri: URIRef = S223.ComputerPrinter
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
            "dataInlet": EthernetInletConnectionPoint,
        },
    }


class CopyMachine(_ElectricalEquipment):
    """A machine that copies documents."""

    _class_iri: URIRef = S223.CopyMachine
    _template = {
        "cp": {
            "electricalInlet": ElectricalInletConnectionPoint,
        },
    }
