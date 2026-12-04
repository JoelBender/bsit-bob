from rdflib import URIRef

from ...connections.air import AirBidirectionalConnectionPoint
from ...connections.liquid import (
    HotWaterInletConnectionPoint,
    HotWaterOutletConnectionPoint,
)
from ...core import BOB, S223, Equipment
from ...enum import Role
from ...template import configure_relations, template_update

_namespace = BOB


class Radiator(Equipment):
    """A heater that warms the room air around it, mostly by natural
    convection and radiation, with hot water flowing through it.
    """

    _class_iri: URIRef = S223.Radiator
    hotWaterInlet: HotWaterInletConnectionPoint
    hotWaterOutlet: HotWaterOutletConnectionPoint
    airPort: AirBidirectionalConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self += Role.Heating  # type: ignore
        self.hotWaterOutlet.paired_to(self.hotWaterInlet)  # type: ignore
