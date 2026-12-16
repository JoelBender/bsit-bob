import logging

from rdflib import URIRef

from ...connections.air import AirInletConnectionPoint, AirOutletConnectionPoint
from ...core import BOB, S223, Equipment
from ...equipment.hvac.damper import Damper
from ...equipment.hvac.fan import Fan
from ...template import configure_relations, template_update

# logging
_log = logging.getLogger(__name__)

# namespace
_namespace = BOB

single_duct_terminal_template = {
    "equipment": {
        ("damper", Damper): {"comment": "Terminal unit damper"},
        # ("flow_sensor", AirFlowSensor): {"comment": "Air flow sensor"}
    },
}

fan_powered_terminal_template = {
    "equipment": {
        ("damper", Damper): {"comment": "Primary air damper"},
        ("fan", Fan): {"comment": "Terminal unit fan"},
    },
}


class TerminalUnit(Equipment):
    """Equipment at the end of an air distribution system that controls the
    air delivered to a space, such as a VAV box.

    Subclasses set ``_template`` to the equipment they contain.  The outlet
    is paired with the inlet; subclasses that mix more than one inlet stream
    set ``_pair_air_inlet`` to false.
    """

    _class_iri: URIRef = S223.TerminalUnit
    _template: dict = {}
    _pair_air_inlet: bool = True
    airInlet: AirInletConnectionPoint
    airOutlet: AirOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update(self._template, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _log.info(f"{self.__class__.__name__}.__init__ {_config} {kwargs}")
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        if self._pair_air_inlet:
            self.airOutlet.paired_to(self.airInlet)  # type: ignore


class SingleDuctTerminal(TerminalUnit):
    """A terminal unit fed by a single supply air duct, with a damper that
    sets the air flow.
    """

    _class_iri: URIRef = S223.SingleDuctTerminal
    _template = single_duct_terminal_template


class DualDuctTerminal(TerminalUnit):
    """A terminal unit fed by a cold supply air duct (``airInlet``) and a
    hot supply air duct (``hotAirInlet``), mixing the two streams to meet
    the space's needs.
    """

    _class_iri: URIRef = S223.DualDuctTerminal
    _pair_air_inlet = False
    hotAirInlet: AirInletConnectionPoint


class FanPoweredTerminal(TerminalUnit):
    """A terminal unit with its own fan as well as a primary air damper; the
    fan can mix in air from the plenum or the space.
    """

    _class_iri: URIRef = S223.FanPoweredTerminal
    _template = fan_powered_terminal_template
