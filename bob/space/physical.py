"""Physical Space subclasses, see also Real Estate Core.
"""

from ..core import BOB, S223, PhysicalSpace
from ..properties.physical import Area

_namespace = BOB


class Site(PhysicalSpace):
    area: Area


class Building(PhysicalSpace):
    area: Area


class Roof(PhysicalSpace):
    area: Area


class OutdoorPhysicalSpace(PhysicalSpace):
    """A physical space outside of any building, such as a courtyard or the
    area around a building.
    """

    _class_iri = S223.OutdoorPhysicalSpace
    area: Area


class Floor(PhysicalSpace):
    area: Area


class Basement(Floor):
    area: Area


class Room(PhysicalSpace):
    area: Area


class Hall(Room):
    area: Area


class Corridor(Room):
    area: Area


class Bathroom(Room):
    area: Area


class Office(Room):
    area: Area


class MechanicalRoom(Room):
    area: Area
