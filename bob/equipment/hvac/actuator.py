import logging
from typing import Dict, Optional

from ...core import S223, Equipment, Property
from ...template import configure_relations, template_update

# logging
_log = logging.getLogger(__name__)

_namespace = S223

"""
 
__|___|__|___|___|__                                                                                  
|     Actuator     |------------s223:actuates-------------------> A (s223:Equipment)                                   
|  s223:Equipment  |------------s223:actuatedByProperty---------> B (s223:Property)
|                  |
|                  |
|__________________|

"""


class Actuator(Equipment):
    """Equipment that moves other equipment, such as a damper or valve
    actuator.  One actuator can move several pieces of equipment, such as an
    exhaust air damper and a mixed air damper on the same linkage, so call
    ``actuates`` once for each.
    """

    _class_iri = S223.Actuator

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _log.info(f"Actuator.__init__ {_config} {kwargs}")
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)

    def actuates(self, equipment: Equipment) -> Equipment:
        """Add equipment this actuator moves, returns the equipment."""
        if not isinstance(equipment, Equipment):
            raise TypeError(f"equipment expected: {equipment!r}")
        self._data_graph.add((self._node_iri, S223.actuates, equipment._node_iri))
        return equipment

    def actuatedby(self, actuatedby: Property):
        self._data_graph.add(
            (self._node_iri, S223.actuatedByProperty, actuatedby._node_iri),
        )
