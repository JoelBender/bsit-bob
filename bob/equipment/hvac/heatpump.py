from rdflib import URIRef

from ...connections.air import AirInletConnectionPoint, AirOutletConnectionPoint
from ...core import BOB, S223, Equipment
from ...template import configure_relations, template_update

_namespace = BOB


class HeatPump(Equipment):
    """Equipment that moves heat from a cooler place to a warmer one with a
    refrigeration cycle, for heating, cooling or both.  The subclasses name
    the heat source and the medium heated or cooled.
    """

    _class_iri: URIRef = S223.HeatPump

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)


class AirToAirHeatPump(HeatPump):
    """A heat pump that exchanges heat between indoor air and outdoor air."""

    _class_iri: URIRef = S223.AirToAirHeatPump
    indoorAirInlet: AirInletConnectionPoint
    indoorAirOutlet: AirOutletConnectionPoint
    outdoorAirInlet: AirInletConnectionPoint
    outdoorAirOutlet: AirOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        super().__init__(config=config, **kwargs)
        self.indoorAirOutlet.paired_to(self.indoorAirInlet)  # type: ignore
        self.outdoorAirOutlet.paired_to(self.outdoorAirInlet)  # type: ignore
