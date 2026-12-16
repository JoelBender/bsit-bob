from pathlib import Path

from bob.connections.air import AirInletConnectionPoint, AirOutletConnectionPoint
from bob.connections.electricity import Electricity_600VLL_3Ph_60HzInletConnectionPoint
from bob.core import S223, bind_model_namespace
from bob.equipment.hvac.fan import Fan
from bob.template import (
    EquipmentFromTemplate,
    config_from_yaml,
)

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")


def test_create_equipment_with_junction_from_yaml(bob_fixture):
    yaml_path = Path(__file__).parent / "yaml_templates" / "equipmentWithJunction.yaml"
    c = config_from_yaml(str(yaml_path))

    ahu = EquipmentFromTemplate(config=c)

    # plain equipment around the fan, so the only fan is the one inside
    assert not isinstance(ahu, Fan)
    assert isinstance(ahu["TheFan"], Fan)

    # the template's air inlet and outlet, which the ducts map to
    assert isinstance(ahu.airInlet, AirInletConnectionPoint)
    assert isinstance(ahu.airOutlet, AirOutletConnectionPoint)
    assert (ahu["TheDuctBefore"].airIn._node_iri, S223.mapsTo, ahu.airInlet._node_iri) in ahu._data_graph
    assert (ahu["TheDuctAfter"].airOut._node_iri, S223.mapsTo, ahu.airOutlet._node_iri) in ahu._data_graph

    # one electrical inlet, which the fan's maps to
    cps = set(ahu._data_graph.objects(ahu._node_iri, S223.hasConnectionPoint))
    assert len(cps) == 3
    assert isinstance(ahu.electricalInlet, Electricity_600VLL_3Ph_60HzInletConnectionPoint)
    assert ahu.electricalInlet._node_iri in cps
    assert (ahu["TheFan"].electricalInlet._node_iri, S223.mapsTo, ahu.electricalInlet._node_iri) in ahu._data_graph
