from rdflib import URIRef

from ...connections.air import AirInletConnectionPoint, AirOutletConnectionPoint
from ...core import BOB, S223, Equipment
from ...template import configure_relations, template_update
from .coil import Coil
from .fan import Fan

_namespace = BOB

fan_coil_unit_template = {
    "equipment": {
        ("fan", Fan): {"comment": "Fan Coil Unit fan"},
        ("coil", Coil): {"comment": "Fan Coil Unit coil"},
    },
}


class FanCoilUnit(Equipment):
    """A unit with a fan that blows air across a coil to heat or cool it.

    It contains a fan and a coil.  Add ``Role.Heating``, ``Role.Cooling``
    or both to say what the unit does, e.g. ``fcu += Role.Heating``.
    """

    _class_iri: URIRef = S223.FanCoilUnit
    airInlet: AirInletConnectionPoint
    airOutlet: AirOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update(fan_coil_unit_template, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self.airOutlet.paired_to(self.airInlet)  # type: ignore
