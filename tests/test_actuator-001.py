"""One actuator can move several pieces of equipment, such as an exhaust
air damper and a mixed air damper on the same linkage.
"""

from pathlib import Path

import pytest

from bob.core import S223, Equipment, bind_model_namespace
from bob.equipment.hvac.actuator import Actuator
from bob.equipment.hvac.damper import Damper
from bob.template import EquipmentFromTemplate, config_from_yaml

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")


def actuated(actuator: Actuator) -> set:
    return set(actuator._data_graph.objects(actuator._node_iri, S223.actuates))


def test_actuator_moves_two_dampers(bob_fixture):
    actuator = Actuator(label="ACT")
    exhaust = Damper(label="EADPR")
    mixed = Damper(label="MADPR")

    assert actuator.actuates(exhaust) is exhaust
    actuator.actuates(mixed)

    assert actuated(actuator) == {exhaust._node_iri, mixed._node_iri}


def test_actuates_needs_equipment(bob_fixture):
    with pytest.raises(TypeError, match="equipment expected"):
        Actuator(label="ACT").actuates("EADPR")  # type: ignore[arg-type]


def test_actuates_from_template(bob_fixture):
    yaml_path = Path(__file__).parent / "yaml_templates" / "linkedDampers.yaml"
    dampers = EquipmentFromTemplate(config=config_from_yaml(str(yaml_path)))

    actuator = dampers["ACT"]
    assert isinstance(actuator, Actuator)
    assert all(isinstance(dampers[name], Equipment) for name in ("EADPR", "MADPR"))
    assert actuated(actuator) == {dampers["EADPR"]._node_iri, dampers["MADPR"]._node_iri}
