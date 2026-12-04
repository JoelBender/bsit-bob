from bob.core import P223, S223, Equipment, Property
from bob.equipment.hvac.actuator import Actuator
from bob.equipment.control.controller import Controller
from bob.template import configure_relations, template_update

_namespace = S223

class _MotorStarter(Actuator):
    _class_iri = P223._MotorStarter
    actuatesProperty: Property

class _VFD(Controller):
    """This is required here so actuatesProperty gets its namespace from S223
    """

    _class_iri = S223.VariableFrequencyDrive
    actuatesProperty: Property


class _ElectricalEquipment(Equipment):
    """Shared base for electrical equipment; adds no type of its own.

    The connection points come from the ``"cp"`` group of ``_template`` so a
    caller can pick a specific electricity medium, either in ``config`` or
    as a keyword argument, e.g.
    ``Motor(label="m", electricalInlet=Electricity_480VLL_3Ph_60HzInletConnectionPoint)``.
    """

    _class_iri = None
    _template: dict = {}

    def __init__(self, config: dict | None = None, **kwargs):
        _config = template_update(self._template, config=config)
        kwargs = {**_config.pop("params", {}), **kwargs}
        _relations = _config.pop("relations", [])
        super().__init__(config=_config, **kwargs)
        configure_relations(self, _relations)
