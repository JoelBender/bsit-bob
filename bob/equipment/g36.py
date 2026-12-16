"""Equipment classes from the ASHRAE Guideline 36 extension of the 223
standard.

Each class adds a ``g36:`` type to an s223 equipment class and builds what
the extension expects of it.  The classes have the extension's names, so
several match the name of the s223 class they extend, such as ``Damper``
and ``Fan``; the s223 classes are imported with a leading underscore.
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
from .hvac.coil import ChilledWaterCoil as _ChilledWaterCoil
from .hvac.coil import ElectricalHeatingCoil as _ElectricalHeatingCoil
from .hvac.coil import HotWaterCoil as _HotWaterCoil
from .hvac.damper import Damper as _Damper
from .hvac.fan import Fan as _Fan
from .hvac.valve import Valve as _Valve

_namespace = BOB


class ChilledWaterValve(_Valve):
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


class HotWaterValve(_Valve):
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


class ChilledWaterCoil(_ChilledWaterCoil):
    """A chilled water coil.  The extension expects it to be connected to a
    ``ChilledWaterValve``.
    """

    _class_iri: URIRef = G36.ChilledWaterCoil


class HotWaterCoil(_HotWaterCoil):
    """A hot water coil.  The extension expects it to be connected to a
    ``HotWaterValve``.
    """

    _class_iri: URIRef = G36.HotWaterCoil


class ElectricHeatingCoil(_ElectricalHeatingCoil):
    """An electric heating coil.  Its ``modulation`` command sets the heat
    output as a percentage.
    """

    _class_iri: URIRef = G36.ElectricHeatingCoil


class Damper(_Damper):
    """A modulating damper."""

    _class_iri: URIRef = G36.Damper


g36_two_position_damper_template: dict[str, dict] = {
    "properties": {("openCloseCommand", OpenCloseCommand): {}},
}


class TwoPositionDamper(_Damper):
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


class Fan(_Fan):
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


class FanWithVFD(Fan):
    """A fan driven by a variable frequency drive: started and stopped by its
    ``onOffCommand``, with its speed set by ``speedCommand`` as a percentage.
    """

    _class_iri: URIRef = G36.FanWithVFD
    _g36_template = g36_fan_with_vfd_template
