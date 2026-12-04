from pathlib import Path

from bob.core import (
    bind_model_namespace,
)
from bob.equipment.network.switch import EthernetSwitch, PowerOverEthernetSwitch

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")


# Test if I can connect PoE to Ethernet
def test_PoE(bob_fixture):
    switch1 = PowerOverEthernetSwitch(label="PoE Switch 1", ports=5, data_rate=1000)
    switch2 = EthernetSwitch(label="Ethernet Switch 1", ports=5, data_rate=1000)

    switch1.port1 >> switch2.port1
