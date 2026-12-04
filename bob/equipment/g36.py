"""Equipment classes from the ASHRAE Guideline 36 extension of the 223
standard.

Each class adds a ``g36:`` type to an s223 equipment class and builds what
the extension expects of it.  The names carry a ``G36`` prefix because the
extension reuses s223 names, such as ``Damper`` and ``Fan``, and bob finds
classes for templates by name.
"""

from rdflib import URIRef

from ..connections.liquid import (
    ChilledWaterInletConnectionPoint,
    ChilledWaterOutletConnectionPoint,
    HotWaterInletConnectionPoint,
    HotWaterOutletConnectionPoint,
)
from ..core import BOB, G36
from ..properties.ratio import PercentCommand
from ..properties.states import OnOffCommand, OpenCloseCommand
from ..template import configure_relations, template_update
from .hvac.coil import ChilledWaterCoil, ElectricalHeatingCoil, HotWaterCoil
from .hvac.damper import Damper
from .hvac.fan import Fan
from .hvac.valve import Valve

_namespace = BOB


class G36ChilledWaterValve(Valve):
    """A valve that controls a flow of chilled water, such as the one that
    serves a chilled water coil.
    """

    _class_iri: URIRef = G36.ChilledWaterValve
    chilledWaterInlet: ChilledWaterInletConnectionPoint
    chilledWaterOutlet: ChilledWaterOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self.chilledWaterOutlet.paired_to(self.chilledWaterInlet)  # type: ignore


class G36HotWaterValve(Valve):
    """A valve that controls a flow of hot water, such as the one that serves
    a hot water coil.
    """

    _class_iri: URIRef = G36.HotWaterValve
    hotWaterInlet: HotWaterInletConnectionPoint
    hotWaterOutlet: HotWaterOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self.hotWaterOutlet.paired_to(self.hotWaterInlet)  # type: ignore


class G36ChilledWaterCoil(ChilledWaterCoil):
    """A chilled water coil.  The extension expects it to be connected to a
    ``G36ChilledWaterValve``.
    """

    _class_iri: URIRef = G36.ChilledWaterCoil


class G36HotWaterCoil(HotWaterCoil):
    """A hot water coil.  The extension expects it to be connected to a
    ``G36HotWaterValve``.
    """

    _class_iri: URIRef = G36.HotWaterCoil


class G36ElectricHeatingCoil(ElectricalHeatingCoil):
    """An electric heating coil.  Its ``modulation`` command sets the heat
    output as a percentage.
    """

    _class_iri: URIRef = G36.ElectricHeatingCoil


class G36Damper(Damper):
    """A modulating damper."""

    _class_iri: URIRef = G36.Damper


g36_two_position_damper_template: dict[str, dict] = {
    "properties": {("openCloseCommand", OpenCloseCommand): {}},
}


class G36TwoPositionDamper(Damper):
    """A damper that is either open or closed, commanded by its
    ``openCloseCommand``.
    """

    _class_iri: URIRef = G36.TwoPositionDamper

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update(g36_two_position_damper_template, config)
        super().__init__(config=_config, **kwargs)


g36_fan_template: dict[str, dict] = {
    "properties": {("onOffCommand", OnOffCommand): {}},
}


class G36Fan(Fan):
    """A fan that is started and stopped by its ``onOffCommand``."""

    _class_iri: URIRef = G36.Fan
    _g36_template: dict[str, dict] = g36_fan_template

    def __init__(self, config: dict | None = None, **kwargs):
        super().__init__(config=template_update(self._g36_template, config), **kwargs)


g36_fan_with_vfd_template: dict[str, dict] = {
    "properties": {
        ("onOffCommand", OnOffCommand): {},
        ("speedCommand", PercentCommand): {},
    },
}


class G36FanWithVFD(G36Fan):
    """A fan driven by a variable frequency drive: started and stopped by its
    ``onOffCommand``, with its speed set by ``speedCommand`` as a percentage.
    """

    _class_iri: URIRef = G36.FanWithVFD
    _g36_template = g36_fan_with_vfd_template
