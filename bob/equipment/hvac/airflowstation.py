from ...connections.air import AirInletConnectionPoint, AirOutletConnectionPoint
from ...core import BOB
from ...sensor import Sensor
from ...sensor.flow import AirFlowSensor

_namespace = BOB


class AirFlowMonitor(AirFlowSensor):
    """An air flow measuring station: a flow sensor installed in the air
    stream, with an inlet and an outlet.
    """

    _class_iri = BOB.AirFlowMonitor
    airInlet: AirInletConnectionPoint
    airOutlet: AirOutletConnectionPoint
    flowSensor: Sensor


# TODO : Create the template and make that the same than the others.
