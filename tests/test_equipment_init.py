"""Equipment classes that build themselves from a module-level template.

Regression test: these classes must pass their template to
``Equipment.__init__`` as ``config=...``.  Unpacking it (``**config``) turns
the template sections (``cp``, ``properties``, ``sensors``) into unexpected
keyword arguments.
"""

import copy

import pytest

from bob.equipment.hvac.compressor import AirCompressor, RefrigerationGasCompressor
from bob.equipment.hvac.scr import SCR
from bob.equipment.hvac.stats import (
    FlowSwitch,
    HighStaticPressureStat,
    MechanicalModulatingThermostat,
    MechanicalOnOffThermostat,
    NetworkRoomSensor,
    NetworkThermostat,
    NetworkThermostat_template,
)
from bob.equipment.hvac.triac import Triac

TEMPLATED_EQUIPMENT = [
    AirCompressor,
    RefrigerationGasCompressor,
    SCR,
    Triac,
    MechanicalOnOffThermostat,
    MechanicalModulatingThermostat,
    NetworkThermostat,
    NetworkRoomSensor,
    HighStaticPressureStat,
    FlowSwitch,
]


@pytest.mark.parametrize("cls", TEMPLATED_EQUIPMENT, ids=lambda c: c.__name__)
def test_create_from_default_template(cls):
    equipment = cls(label=f"test-{cls.__name__}")
    assert str(equipment.label) == f"test-{cls.__name__}"


def test_template_connection_points_created():
    compressor = AirCompressor(label="compressor")
    # "electricalInlet" comes from compressor_template["cp"]
    assert compressor.electricalInlet in compressor._connection_points.values()


def test_caller_config_not_mutated():
    config = copy.deepcopy(NetworkThermostat_template)
    config["params"] = {"comment": "from params"}
    before = copy.deepcopy(config)

    NetworkThermostat(config=config, label="thermostat")

    assert config == before
