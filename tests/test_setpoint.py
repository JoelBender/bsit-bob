"""Setpoints are quantifiable properties with the Setpoint aspect.

The standard has no setpoint class, so bob's setpoint classes have bob IRIs
and their objects are typed s223:QuantifiableProperty.
"""

import pytest
from rdflib import RDF

from bob.core import BOB, S223, Setpoint, data_graph
from bob.enum import Aspect
from bob.sensor.flow import FlowSetpoint
from bob.sensor.gas import GasConcentrationSetpoint
from bob.sensor.humidity import HumiditySetpoint
from bob.sensor.temperature import TemperatureSetpoint

SETPOINTS = [Setpoint, FlowSetpoint, GasConcentrationSetpoint, HumiditySetpoint, TemperatureSetpoint]


@pytest.mark.parametrize("cls", SETPOINTS, ids=lambda c: c.__name__)
def test_setpoint_types_and_aspect(cls):
    node = cls(label=f"test-{cls.__name__}")
    types = set(data_graph.objects(node._node_iri, RDF.type))
    assert S223.QuantifiableProperty in types
    assert BOB[cls.__name__] in types
    assert S223.Setpoint not in types
    assert (node._node_iri, S223.hasAspect, Aspect.Setpoint._node_iri) in data_graph


def test_setpoint_keeps_given_aspects():
    node = TemperatureSetpoint(label="test-heating-setpoint", hasAspect=Aspect.Maximum)
    aspects = set(data_graph.objects(node._node_iri, S223.hasAspect))
    assert aspects == {Aspect.Setpoint._node_iri, Aspect.Maximum._node_iri}
