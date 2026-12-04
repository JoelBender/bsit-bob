from pathlib import Path

from bob.connections.electricity import ElectricalInletConnectionPoint
from bob.core import Equipment, bind_model_namespace
from bob.equipment.hvac.fan import Fan

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")


def test_create_fan(bob_fixture):
    _config = {
        "params": {
            "label": "VA-1",
            "comment": "Supply Fan",
            "electricalInlet": ElectricalInletConnectionPoint,
        },
        "sensors": {},
        "equipment": {("VA1-VFD", Equipment): {"comment": "VFD for VA-1"}},
    }
    fan1 = Fan(
        config=_config,
    )

    fan2 = Fan(
        label="VA-2",
        electricalInlet=ElectricalInletConnectionPoint,
    )
