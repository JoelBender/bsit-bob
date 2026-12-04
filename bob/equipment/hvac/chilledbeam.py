from rdflib import URIRef

from ...connections.air import AirBidirectionalConnectionPoint
from ...connections.liquid import (
    ChilledWaterInletConnectionPoint,
    ChilledWaterOutletConnectionPoint,
)
from ...core import BOB, S223, Equipment
from ...enum import Role
from ...template import configure_relations, template_update

_namespace = BOB


class ChilledBeam(Equipment):
    """A beam in or below the ceiling that cools the room air around it with
    chilled water flowing through it.
    """

    _class_iri: URIRef = S223.ChilledBeam
    chilledWaterInlet: ChilledWaterInletConnectionPoint
    chilledWaterOutlet: ChilledWaterOutletConnectionPoint
    airPort: AirBidirectionalConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self += Role.Cooling  # type: ignore
        self.chilledWaterOutlet.paired_to(self.chilledWaterInlet)  # type: ignore
