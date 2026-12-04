from typing import Dict, Optional

from bob.properties import PercentCommand
from bob.properties.electricity import Amps, ElectricPowerkW
from bob.properties.states import OnOffCommand

from ...connections.air import (
    AirBidirectionalConnectionPoint,
    AirInletConnectionPoint,
    AirOutletConnectionPoint,
)
from ...connections.electricity import (
    ElectricalInletConnectionPoint,
    Electricity_240VLL_1Ph_60HzInletConnectionPoint,
    Electricity_600VLL_3Ph_60HzInletConnectionPoint,
)
from ...connections.light import LightInfraredOutletConnectionPoint
from ...connections.liquid import (
    ChilledWaterInletConnectionPoint,
    ChilledWaterOutletConnectionPoint,
    HotWaterInletConnectionPoint,
    HotWaterOutletConnectionPoint,
    WaterBidirectionalConnectionPoint,
    WaterInletConnectionPoint,
    WaterOutletConnectionPoint,
)
from ...connections.refrigerant import (
    RefrigerantBidirectionalConnectionPoint,
    RefrigerantInletConnectionPoint,
    RefrigerantOutletConnectionPoint,
)
from ...core import BOB, S223, Equipment, PropertyReference
from ...enum import (  # , R134a, R404a, R407c, R448a, R449a, R452a, R454b, R507a
    Refrigerant,
    Role,
)
from ...properties.force import Pressure
from ...properties.temperature import Temperature
from ...template import template_update

_namespace = BOB

coil_template: dict[str, dict] = {
    "cp": {},
    "properties": {
        ("averageSurfaceTemperature", Temperature): {},
        ("internalPressure", Pressure): {},
        ("internalTemperature", Temperature): {},
    },
}


class Coil(Equipment):
    _class_iri = S223.Coil
    airInlet: AirInletConnectionPoint
    airOutlet: AirOutletConnectionPoint
    # Those could come from a valve, SCR, Triac, etc...
    modulation: PropertyReference
    onOffCommand: PropertyReference

    def __init__(self, config: dict | None = None, **kwargs):
        if config is None:
            config = coil_template.copy()
        config["properties"] = config.get("properties", coil_template["properties"])
        kwargs = {**config.pop("params", {}), **kwargs}
        super().__init__(config=config, **kwargs)
        self.airOutlet.paired_to(self.airInlet)  # type: ignore


class WaterCoil(Coil):
    _class_iri = S223.Coil
    waterInlet: WaterInletConnectionPoint
    waterOutlet: WaterOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        if config is None:
            config = coil_template.copy()
        config["properties"] = config.get("properties", coil_template["properties"])
        kwargs = {**config.pop("params", {}), **kwargs}
        super().__init__(config=config, **kwargs)
        self.waterOutlet.paired_to(self.waterInlet)  # type: ignore


class CoolingCoil(Coil):
    """A coil that cools the air passing over it.  The subclasses name what
    carries the cold, such as chilled water or refrigerant.
    """

    _class_iri = S223.CoolingCoil

    def __init__(self, config: dict | None = None, **kwargs):
        super().__init__(config=config, **kwargs)
        self += Role.Cooling  # type: ignore


class DXCoolingCoil(CoolingCoil):
    """A direct-expansion cooling coil, cooled by refrigerant evaporating in
    it.
    """

    _class_iri = BOB.DXCoolingCoil
    refrigerantInlet: RefrigerantInletConnectionPoint
    refrigerantOutlet: RefrigerantOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        super().__init__(config=_config, **kwargs)
        self.refrigerantOutlet.paired_to(self.refrigerantInlet)  # type: ignore


class ChilledWaterCoil(CoolingCoil):
    """A cooling coil with chilled water flowing through it."""

    _class_iri = BOB.ChilledWaterCoil
    chilledWaterInlet: ChilledWaterInletConnectionPoint
    chilledWaterOutlet: ChilledWaterOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        super().__init__(config=_config, **kwargs)
        self.chilledWaterOutlet.paired_to(self.chilledWaterInlet)  # type: ignore


class HeatingCoil(Coil):
    """A coil that heats the air passing over it.  The subclasses name what
    carries the heat, such as hot water.
    """

    _class_iri = S223.HeatingCoil

    def __init__(self, config: dict | None = None, **kwargs):
        super().__init__(config=config, **kwargs)
        self += Role.Heating  # type: ignore


class HotWaterCoil(HeatingCoil):
    """A heating coil with hot water flowing through it."""

    _class_iri = BOB.HotWaterCoil
    hotWaterInlet: HotWaterInletConnectionPoint
    hotWaterOutlet: HotWaterOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        super().__init__(config=_config, **kwargs)
        self.hotWaterOutlet.paired_to(self.hotWaterInlet)  # type: ignore


class HeatpumpCoil(Coil):
    _class_iri = S223.Coil
    gasPortA: RefrigerantBidirectionalConnectionPoint
    gasPortB: RefrigerantBidirectionalConnectionPoint
    # airInlet: AirInletConnectionPoint
    # airOutlet: AirOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update(coil_template, config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        super().__init__(config=_config, **kwargs)
        self += Role.Heating  # type: ignore
        self += Role.Cooling  # type: ignore
        self.gasPortB.paired_to(self.gasPortA)  # type: ignore

    def set_gas_type(self, gas: Refrigerant):
        self.set_medium(["gasPortA", "gasPortB"], gas)  # type: ignore


electric_resistance_element_template: dict[str, dict] = {
    "cp": {"electricalInlet": ElectricalInletConnectionPoint},
}


class ElectricResistanceElement(Equipment):
    """Equipment that makes heat by passing electricity through a resistance.
    The subclasses say what it heats, such as air or water, and set a
    specific electrical inlet.
    """

    _class_iri = S223.ElectricResistanceElement

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update(electric_resistance_element_template, config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        super().__init__(config=_config, **kwargs)
        self += Role.Heating  # type: ignore


# Electrical Coil
electricalheating_template: dict[str, dict] = {
    "cp": {"electricalInlet": Electricity_600VLL_3Ph_60HzInletConnectionPoint},
    "properties": {
        ("amps", Amps): {},
        ("kW", ElectricPowerkW): {},
        ("modulation", PercentCommand): {},
        ("onOffCommand", OnOffCommand): {},
    },
}


class ElectricalHeatingCoil(ElectricResistanceElement):
    """An electric resistance element that heats the air passing over it."""

    _class_iri = BOB.ElectricalHeatingCoil
    airInlet: AirInletConnectionPoint
    airOutlet: AirOutletConnectionPoint
    # Those could come from a valve, SCR, Triac, etc...
    modulation: PropertyReference
    onOffCommand: PropertyReference

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update(electricalheating_template, config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        super().__init__(config=_config, **kwargs)
        self.airOutlet.paired_to(self.airInlet)  # type: ignore


# Electrical Coil
electricalradiant_template: dict[str, dict] = {
    "cp": {"electricalInlet": Electricity_240VLL_1Ph_60HzInletConnectionPoint},
    "properties": {
        ("amps", Amps): {},
        ("kW", ElectricPowerkW): {},
    },
}


# Baseboard, radiant panel, heating floor
class RadiantHeater(Equipment):
    """An electric heater, such as a radiant panel or a heated floor, that
    warms people and surfaces mostly by giving off infrared radiation.
    """

    _class_iri = S223.RadiantHeater
    airContact: AirBidirectionalConnectionPoint
    infraredOutlet: LightInfraredOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update(electricalradiant_template, config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        super().__init__(config=_config, **kwargs)
        self += Role.Heating  # type: ignore


# Water heaters
element_template: dict[str, dict] = {
    "cp": {"electricalInlet": Electricity_240VLL_1Ph_60HzInletConnectionPoint},
    "properties": {
        ("amps", Amps): {},
        ("kW", ElectricPowerkW): {},
        ("modulation", PercentCommand): {},
        ("onOffCommand", OnOffCommand): {},
    },
}


class ImmersedResistanceHeaterElement(ElectricResistanceElement):
    """An electric resistance element immersed in the water it heats, as in
    a water heater.
    """

    _class_iri = BOB.ImmersedResistanceHeaterElement
    fluidContact: WaterBidirectionalConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update(element_template, config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        super().__init__(config=_config, **kwargs)
