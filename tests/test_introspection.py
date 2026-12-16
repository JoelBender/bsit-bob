"""Template class names resolve to the s223 class unless they ask for g36."""

import pytest

from bob.core import Zone, ZoneGroup
from bob.equipment import g36
from bob.equipment.hvac.coil import ChilledWaterCoil, HotWaterCoil
from bob.equipment.hvac.damper import Damper
from bob.equipment.hvac.fan import Fan
from bob.introspection import get_class_from_name
from bob.producer import g36 as g36_producer


@pytest.mark.parametrize(
    "cls", [Fan, Damper, ChilledWaterCoil, HotWaterCoil, Zone, ZoneGroup], ids=lambda c: c.__name__,
)
def test_bare_name_finds_s223_class(cls):
    assert get_class_from_name(cls.__name__) is cls


@pytest.mark.parametrize(
    "cls",
    [
        g36.Fan,
        g36.FanWithVFD,
        g36.Damper,
        g36.TwoPositionDamper,
        g36.ChilledWaterCoil,
        g36.HotWaterValve,
        g36_producer.Zone,
        g36_producer.ZoneGroup,
    ],
    ids=lambda c: c.__name__,
)
def test_g36_prefix_finds_g36_class(cls):
    assert get_class_from_name(f"g36.{cls.__name__}") is cls


@pytest.mark.parametrize("name", ["g36._Fan", "g36.G36Sequence", "g36.Missing"])
def test_g36_prefix_unknown_class(name):
    with pytest.raises(TypeError):
        get_class_from_name(name)


def test_g36_sequences_keep_bare_names():
    assert get_class_from_name("G36VAVCoolingOnly") is g36_producer.G36VAVCoolingOnly
