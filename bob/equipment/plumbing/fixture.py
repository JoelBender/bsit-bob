"""Plumbing fixtures: equipment that takes water from a supply and returns
it to a drain.
"""

from rdflib import URIRef

from ...connections.liquid import WaterInletConnectionPoint, WaterOutletConnectionPoint
from ...core import BOB, S223, Equipment

_namespace = BOB


class _WaterFixture(Equipment):
    """Shared connection points for plumbing fixtures: a water supply inlet
    and a water outlet to the drain.
    """

    _class_iri: URIRef | None = None
    waterInlet: WaterInletConnectionPoint
    waterOutlet: WaterOutletConnectionPoint


class Bathtub(_WaterFixture):
    """A tub filled with water for bathing."""

    _class_iri: URIRef = S223.Bathtub


class Shower(_WaterFixture):
    """A fixture that sprays water over a person."""

    _class_iri: URIRef = S223.Shower


class Sink(_WaterFixture):
    """A basin with a water supply and a drain, for washing."""

    _class_iri: URIRef = S223.Sink


class FlushToilet(_WaterFixture):
    """A toilet that uses a flush of water to empty its bowl."""

    _class_iri: URIRef = S223.FlushToilet


class WaterOutlet(_WaterFixture):
    """A point where water is drawn from the supply, such as a hose bibb or a drinking fountain."""

    _class_iri: URIRef = S223.WaterOutlet
