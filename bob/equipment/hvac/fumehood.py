from rdflib import URIRef

from ...connections.air import AirInletConnectionPoint, AirOutletConnectionPoint
from ...core import BOB, S223, Equipment
from ...template import configure_relations, template_update

_namespace = BOB


class FumeHood(Equipment):
    """An enclosure that draws air in at its face and exhausts it, to keep
    fumes away from the people working there.
    """

    _class_iri: URIRef = S223.FumeHood
    airInlet: AirInletConnectionPoint
    airOutlet: AirOutletConnectionPoint

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update({}, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
        self.airOutlet.paired_to(self.airInlet)  # type: ignore
