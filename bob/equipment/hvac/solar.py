from rdflib import URIRef

from ...connections.light import LightInletConnectionPoint
from ...connections.liquid import WaterInletConnectionPoint, WaterOutletConnectionPoint
from ...core import BOB, S223, Equipment
from ...template import configure_relations, template_update

_namespace = BOB


class SolarThermalCollector(Equipment):
    """A panel that absorbs sunlight and uses it to heat water flowing
    through it.
    """

    _class_iri: URIRef = S223.SolarThermalCollector
    lightInlet: LightInletConnectionPoint
    waterInlet: WaterInletConnectionPoint
    waterOutlet: WaterOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self.waterOutlet.paired_to(self.waterInlet)  # type: ignore
