"""Equipment classes from the ASHRAE Guideline 36 extension of the 223
standard.

Each class adds a ``g36:`` type to an s223 equipment class and builds what
the extension expects of it.  The names carry a ``G36`` prefix because the
extension reuses s223 names, such as ``Damper`` and ``Fan``, and bob finds
classes for templates by name.
"""

from rdflib import URIRef

from ..connections.liquid import (
    ChilledWaterInletConnectionPoint,
    ChilledWaterOutletConnectionPoint,
)
from ..core import BOB, G36
from ..template import configure_relations, template_update
from .hvac.valve import Valve

_namespace = BOB


class G36ChilledWaterValve(Valve):
    """A valve that controls a flow of chilled water, such as the one that
    serves a chilled water coil.
    """

    _class_iri: URIRef = G36.ChilledWaterValve
    chilledWaterInlet: ChilledWaterInletConnectionPoint
    chilledWaterOutlet: ChilledWaterOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self.chilledWaterOutlet.paired_to(self.chilledWaterInlet)  # type: ignore
