from rdflib import URIRef

from ...connections.air import AirInletConnectionPoint, AirOutletConnectionPoint
from ...connections.liquid import WaterInletConnectionPoint, WaterOutletConnectionPoint
from ...connections.thermal import ThermalContactBidirectionalConnectionPoint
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


class GroundToAirHeatPump(HeatPump):
    """A heat pump that exchanges heat between the ground, through thermal
    contact, and the air passing through it.
    """

    _class_iri: URIRef = S223.GroundToAirHeatPump
    airInlet: AirInletConnectionPoint
    airOutlet: AirOutletConnectionPoint
    groundContact: ThermalContactBidirectionalConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        super().__init__(config=config, **kwargs)
        self.airOutlet.paired_to(self.airInlet)  # type: ignore


class WaterToAirHeatPump(HeatPump):
    """A heat pump that exchanges heat between a water loop and the air
    passing through it.
    """

    _class_iri: URIRef = S223.WaterToAirHeatPump
    airInlet: AirInletConnectionPoint
    airOutlet: AirOutletConnectionPoint
    waterInlet: WaterInletConnectionPoint
    waterOutlet: WaterOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        super().__init__(config=config, **kwargs)
        self.airOutlet.paired_to(self.airInlet)  # type: ignore
        self.waterOutlet.paired_to(self.waterInlet)  # type: ignore


class WaterToWaterHeatPump(HeatPump):
    """A heat pump that moves heat from a source water loop to a load water
    loop.
    """

    _class_iri: URIRef = S223.WaterToWaterHeatPump
    sourceWaterInlet: WaterInletConnectionPoint
    sourceWaterOutlet: WaterOutletConnectionPoint
    loadWaterInlet: WaterInletConnectionPoint
    loadWaterOutlet: WaterOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        super().__init__(config=config, **kwargs)
        self.sourceWaterOutlet.paired_to(self.sourceWaterInlet)  # type: ignore
        self.loadWaterOutlet.paired_to(self.loadWaterInlet)  # type: ignore
