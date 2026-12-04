from pathlib import Path

from bob.connections.liquid import (
    Glycol15PercentInletConnectionPoint,
    Glycol15PercentOutletConnectionPoint,
)
from bob.core import (
    Equipment,
    bind_model_namespace,
)
from bob.equipment.hvac.pump import Pump

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")


# Test if I can connect Water to Glycol15Percent
def test_GlycolAndWater(bob_fixture):
    glycol_equip = {
        "cp": {
            "waterInlet": Glycol15PercentInletConnectionPoint,
            "waterOutlet": Glycol15PercentOutletConnectionPoint,
        },
    }
    water_pump = Pump(label="WaterPump")
    glycol_equip = Equipment(label="Glycol Valve", config=glycol_equip)

    water_pump >> glycol_equip
