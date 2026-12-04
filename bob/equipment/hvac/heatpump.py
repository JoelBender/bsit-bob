from rdflib import URIRef

from ...core import BOB, S223, Equipment
from ...template import configure_relations, template_update

_namespace = BOB


class HeatPump(Equipment):
    """Equipment that moves heat from a cooler place to a warmer one with a
    refrigeration cycle, for heating, cooling or both.  The subclasses name
    the heat source and the medium heated or cooled.
    """

    _class_iri: URIRef = S223.HeatPump

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
