from rdflib import URIRef

from ...connections.liquid import FluidInletConnectionPoint, FluidOutletConnectionPoint
from ...core import BOB, S223, Equipment
from ...template import configure_relations, template_update

_namespace = BOB


class ThermalEnergyStorageUnit(Equipment):
    """Equipment that stores heat or cold to use later, such as a chilled
    water or ice storage tank.

    The medium is water by default; set ``hasMedium`` on the connection
    points for another fluid.
    """

    _class_iri: URIRef = S223.ThermalEnergyStorageUnit
    fluidInlet: FluidInletConnectionPoint
    fluidOutlet: FluidOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self.fluidOutlet.paired_to(self.fluidInlet)  # type: ignore
