"""Plumbing valves."""

from rdflib import URIRef

from ...connections.liquid import WaterInletConnectionPoint, WaterOutletConnectionPoint
from ...core import BOB, S223
from ...equipment.hvac.valve import Valve
from ...template import configure_relations, template_update

_namespace = BOB


class _WaterValve(Valve):
    """Shared set-up for plumbing valves: one water inlet, one water
    outlet, with water passing from the inlet to the outlet.
    """

    # no class of its own, but Valve has declared the type as URIRef
    _class_iri: URIRef | None = None  # type: ignore[assignment]
    waterInlet: WaterInletConnectionPoint
    waterOutlet: WaterOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self.waterOutlet.paired_to(self.waterInlet)  # type: ignore[attr-defined]


class Drain(_WaterValve):
    """A valve that lets water leave a fixture or a system."""

    _class_iri: URIRef = S223.Drain


class Faucet(_WaterValve):
    """A valve that releases water from a supply line, such as a tap over a
    sink.
    """

    _class_iri: URIRef = S223.Faucet
