from typing import Dict, Optional

from bob.enum import ElectricalPhaseIdentifier, Numerical
from bob.properties.electricity import (
    ElectricApparentEnergy,
    ElectricApparentPower,
    ElectricEnergy,
    ElectricPower,
    ElectricReactiveEnergy,
    ElectricReactivePower,
    Frequency,
    PowerFactor,
    Volts,
)
from bob.sensor.electricity import ElectricCurrentSensor, VoltageSensor

from ...core import BOB, S223, UNIT, Equipment, Node, URIRef
from ...template import template_update

_namespace = BOB

three_phase_electricalmeter_template = {
    "properties": {
        ("energy", ElectricEnergy): {
            "hasUnit": UNIT["KiloW-HR"],
            "comment": "Real Energy Consumption",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kW_total", ElectricPower): {
            "hasUnit": UNIT["KiloW"],
            "comment": "Total Real Power",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kVAR_total", ElectricReactivePower): {
            "hasUnit": UNIT["KiloV-A_Reactive"],
            "comment": "Total Reactive Power",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kVA_total", ElectricApparentPower): {
            "hasUnit": UNIT["KiloV-A"],
            "comment": "Total Apparent Power",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("power_factor", PowerFactor): {"comment": "Total Power Factor"},
        ("voltage_ll_avg", Volts): {
            "comment": "Voltage L-L Average",
            "hasAspect": [ElectricalPhaseIdentifier.ABC, Numerical.LineLineVoltage],
        },
        ("voltage_ln_avg", Volts): {
            "comment": "Voltage L-N Average",
            "hasAspect": [
                ElectricalPhaseIdentifier.ABC,
                Numerical.LineNeutralVoltage,
            ],
        },
        ("current_avg", Volts): {
            "comment": "Current Average",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kW_A", ElectricPower): {
            "hasUnit": UNIT["KiloW"],
            "comment": "Real Power Phase A",
            "hasAspect": ElectricalPhaseIdentifier.A,
        },
        ("kW_B", ElectricPower): {
            "hasUnit": UNIT["KiloW"],
            "comment": "Real Power Phase B",
            "hasAspect": ElectricalPhaseIdentifier.B,
        },
        ("kW_C", ElectricPower): {
            "hasUnit": UNIT["KiloW"],
            "comment": "Real Power Phase C",
            "hasAspect": ElectricalPhaseIdentifier.C,
        },
        ("power_factor_A", PowerFactor): {
            "comment": "Power Factor Phase A",
            "hasAspect": ElectricalPhaseIdentifier.A,
        },
        ("power_factor_B", PowerFactor): {
            "comment": "Power Factor Phase B",
            "hasAspect": ElectricalPhaseIdentifier.B,
        },
        ("power_factor_C", PowerFactor): {
            "comment": "Power Factor Phase C",
            "hasAspect": ElectricalPhaseIdentifier.C,
        },
        ("frequency", Frequency): {
            "comment": "Frequency",
            "hasAspect": Numerical.Frequency,
        },
        ("kVAh", ElectricApparentEnergy): {
            "hasUnit": UNIT["KiloV-A-HR"],
            "comment": "Apparent Energy Consumption",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kVARh", ElectricReactiveEnergy): {
            "hasUnit": UNIT["KiloV-A_Reactive-HR"],
            "comment": "Reactive Energy Consumption",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kVA_A", ElectricApparentPower): {
            "hasUnit": UNIT["KiloV-A"],
            "comment": "Apparent Power Phase A",
            "hasAspect": ElectricalPhaseIdentifier.A,
        },
        ("kVA_B", ElectricApparentPower): {
            "hasUnit": UNIT["KiloV-A"],
            "comment": "Apparent Power Phase B",
            "hasAspect": ElectricalPhaseIdentifier.B,
        },
        ("kVA_C", ElectricApparentPower): {
            "hasUnit": UNIT["KiloV-A"],
            "comment": "Apparent Power Phase C",
            "hasAspect": ElectricalPhaseIdentifier.C,
        },
        ("kVAR_A", ElectricReactivePower): {
            "hasUnit": UNIT["KiloV-A_Reactive"],
            "comment": "Reactive Power Phase A",
            "hasAspect": ElectricalPhaseIdentifier.A,
        },
        ("kVAR_B", ElectricReactivePower): {
            "hasUnit": UNIT["KiloV-A_Reactive"],
            "comment": "Reactive Power Phase B",
            "hasAspect": ElectricalPhaseIdentifier.B,
        },
        ("kVAR_C", ElectricReactivePower): {
            "hasUnit": UNIT["KiloV-A_Reactive"],
            "comment": "Reactive Power Phase C",
            "hasAspect": ElectricalPhaseIdentifier.C,
        },
        ("kW_present_demand", ElectricPower): {
            "hasUnit": UNIT["KiloW"],
            "comment": "Total Real Power Present Demand",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kVAR_present_demand", ElectricReactivePower): {
            "hasUnit": UNIT["KiloV-A_Reactive"],
            "comment": "Total Reactive Power Present Demand",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kVA_present_demand", ElectricApparentPower): {
            "hasUnit": UNIT["KiloV-A"],
            "comment": "Total Apparent Power Present Demand",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kW_max_demand", ElectricPower): {
            "hasUnit": UNIT["KiloW"],
            "comment": "Total Real Power Maximum Demand",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kVAR_max_demand", ElectricReactivePower): {
            "hasUnit": UNIT["KiloV-A_Reactive"],
            "comment": "Total Reactive Power Maximum Demand",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kVA_max_demand", ElectricApparentPower): {
            "hasUnit": UNIT["KiloV-A"],
            "comment": "Total Apparent Power Maximum Demand",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
        ("kWh_A", ElectricEnergy): {
            "hasUnit": UNIT["KiloW-HR"],
            "comment": "Real Energy Consumption Phase A",
            "hasAspect": ElectricalPhaseIdentifier.A,
        },
        ("kWh_B", ElectricEnergy): {
            "hasUnit": UNIT["KiloW-HR"],
            "comment": "Real Energy Consumption Phase B",
            "hasAspect": ElectricalPhaseIdentifier.B,
        },
        ("kWh_C", ElectricEnergy): {
            "hasUnit": UNIT["KiloW-HR"],
            "comment": "Real Energy Consumption Phase C",
            "hasAspect": ElectricalPhaseIdentifier.C,
        },
        ("max_power", ElectricPower): {
            "hasUnit": UNIT["KiloW"],
            "comment": "Maximum Power of Equipment",
            "hasAspect": ElectricalPhaseIdentifier.ABC,
        },
    },
    "sensors": {
        ("VoltageAB", VoltageSensor): {
            "comment": "Voltage reading A-B",
            # "ofMedium": Electricity,
            "hasAspect": ElectricalPhaseIdentifier.AB,
        },
        ("VoltageAC", VoltageSensor): {
            "comment": "Voltage reading C-A",
            # "ofMedium": Electricity,
            "hasAspect": ElectricalPhaseIdentifier.CA,
        },
        ("VoltageBC", VoltageSensor): {
            "comment": "Voltage reading B-C",
            # "ofMedium": Electricity,
            "hasAspect": ElectricalPhaseIdentifier.BC,
        },
        ("VoltageAN", VoltageSensor): {
            "comment": "Voltage reading A-N",
            # "ofMedium": Electricity,
            "hasAspect": ElectricalPhaseIdentifier.A,
        },
        ("VoltageBN", VoltageSensor): {
            "comment": "Voltage reading B-N",
            # "ofMedium": Electricity,
            "hasAspect": ElectricalPhaseIdentifier.B,
        },
        ("VoltageCN", VoltageSensor): {
            "comment": "Voltage reading C-N",
            # "ofMedium": Electricity,
            "hasAspect": ElectricalPhaseIdentifier.C,
        },
        ("CurrentPhaseA", ElectricCurrentSensor): {
            "comment": "Current reading of phase A",
            # "ofMedium": Electricity,
            "hasAspect": ElectricalPhaseIdentifier.A,
        },
        ("CurrentPhaseB", ElectricCurrentSensor): {
            "comment": "Current reading of phase B",
            # "ofMedium": Electricity,
            "hasAspect": ElectricalPhaseIdentifier.B,
        },
        ("CurrentPhaseC", ElectricCurrentSensor): {
            "comment": "Current reading of phase C",
            # "ofMedium": Electricity,
            "hasAspect": ElectricalPhaseIdentifier.C,
        },
    },
}


class ElectricityMeter(Equipment):
    """Equipment that measures electricity.  To meet the standard it must
    contain at least one current sensor and one voltage sensor, observing
    an electrical connection or connection point.
    """

    _class_iri: URIRef = S223.ElectricityMeter


class ThreePhaseElectricalMeter(ElectricityMeter):
    """This is an attemp to model a complete Electrical meter
    starting with all the voltages and current sensors.
    All other information being results
    of calculation based on those measures.

    To create one, you must specify a medium and a label
    Sensors will be added to the Meter Equipment and be available
    by square bracket requests.

    """

    _class_iri: URIRef = BOB.ThreePhaseElectricalMeter

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update(three_phase_electricalmeter_template, config)
        if "medium" not in kwargs:
            raise ValueError(
                "You must provide medium when defining an electrical meter",
            )
        _medium = kwargs.pop("medium")
        for k, v in _config["sensors"].items():
            v["ofMedium"] = _medium

        kwargs = {**_config.pop("params", {}), **kwargs}
        super().__init__(config=_config, **kwargs)

    def set_measurement_location(self, node: Node | None = None):
        self.set_voltage_measurement_location(node)
        self.set_current_measurement_location(node)

    def set_voltage_measurement_location(self, node: Node | None = None):
        for each in self._sensors:  # type: ignore
            if isinstance(each, VoltageSensor):
                each % node  # type: ignore

    def set_current_measurement_location(self, node: Node | None = None):
        for each in self._sensors:  # type: ignore
            if isinstance(each, ElectricCurrentSensor):
                each % node  # type: ignore
