from pathlib import Path

import pytest

from bob.connections.air import AirInletConnectionPoint, AirOutletConnectionPoint
from bob.core import S223, Junction, System, bind_model_namespace
from bob.template import (
    SystemFromTemplate,
    config_from_yaml,
)

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")


def test_open_yaml(bob_fixture):
    yaml_path = Path(__file__).parent / "yaml_templates" / "ahuAsSystem.yaml"
    c = config_from_yaml(str(yaml_path))
    assert c is not None
    assert isinstance(c, dict)
    assert c["params"]["label"] == "AHU"
    assert c["params"]["comment"] == "AHU delivering air to 2 VAV boxes"


def test_create_system_from_yaml(bob_fixture):
    yaml_path = Path(__file__).parent / "yaml_templates" / "ahuAsSystem.yaml"
    c = config_from_yaml(str(yaml_path))

    ahu = SystemFromTemplate(config=c)

    assert len(ahu._junctions) == 4
    assert len(ahu._equipment) == 9
    assert len(ahu._sensors) == 1

    assert ahu["SA-T"].hasObservationLocation == ahu["SupplyAirDuct"].supplyAir

    # the template creates the junction's connection points on demand
    mixed_air = ahu["MixedAirDuct"]
    assert isinstance(mixed_air, Junction)
    assert isinstance(mixed_air.fromReturnAir, AirInletConnectionPoint)
    assert isinstance(mixed_air.fromOutdoorAir, AirInletConnectionPoint)
    assert isinstance(mixed_air.toFilter, AirOutletConnectionPoint)

    # members of a system are equipment or systems, not junctions
    members = set(ahu._data_graph.objects(ahu._node_iri, S223.hasMember))
    assert len(members) == 10
    assert not any(junction._node_iri in members for junction in ahu._junctions)


def test_junction_is_not_system_member(bob_fixture):
    with pytest.raises(TypeError):
        System(label="system") > Junction(label="junction")
