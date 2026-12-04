from typing import Any, Dict

from bob.properties.light import Brightness, CorrelatedColorTemperature, Duv
from bob.properties.states import DaylightDetected

from ..core import (
    BOB,
    S223,
    PropertyReference,
)
from ..enum import Light
from .sensor import Sensor, split_kwargs

_namespace = BOB


class LightSensor(Sensor):
    """A sensor that observes some aspect of light."""

    _class_iri = S223.LightSensor


class DaylightSensor(LightSensor):
    """A light sensor that detects whether daylight is present."""

    _class_iri = BOB.DaylightSensor
    # measuresMedium: Medium = Light
    observes: PropertyReference  # visible light level -- units?

    def __init__(self, config: dict[str, Any] = {}, **kwargs: Any) -> None:
        _sensor_kwargs, _property_kwargs = split_kwargs(kwargs)

        observed_property = DaylightDetected(
            label="observed_property",  # needs more focus
            ofMedium=Light.Visible,
            **_property_kwargs,
        )
        _sensor_kwargs["observed_property"] = observed_property

        super().__init__(config=config, **_sensor_kwargs)


class IlluminanceSensor(LightSensor):
    """A light sensor that observes illuminance (light level, in lux by
    default) of visible light.
    """

    _class_iri = S223.IlluminanceSensor
    observes: PropertyReference

    def __init__(self, config: dict[str, Any] = {}, **kwargs: Any) -> None:
        _sensor_kwargs, _property_kwargs = split_kwargs(kwargs)
        _property_kwargs.setdefault("ofMedium", Light.Visible)

        observed_property = Brightness(
            label="observed_property",
            **_property_kwargs,
        )
        _sensor_kwargs["observed_property"] = observed_property

        super().__init__(config=config, **_sensor_kwargs)


class CorrelatedColorTemperatureSensor(LightSensor):
    """A light sensor that observes the correlated color temperature of
    visible light (kelvin by default).
    """

    _class_iri = S223.CorrelatedColorTemperatureSensor
    observes: PropertyReference

    def __init__(self, config: dict[str, Any] = {}, **kwargs: Any) -> None:
        _sensor_kwargs, _property_kwargs = split_kwargs(kwargs)
        _property_kwargs.setdefault("ofMedium", Light.Visible)

        observed_property = CorrelatedColorTemperature(
            label="observed_property",
            **_property_kwargs,
        )
        _sensor_kwargs["observed_property"] = observed_property

        super().__init__(config=config, **_sensor_kwargs)


class DuvSensor(LightSensor):
    """A light sensor that observes the Duv of visible light."""

    _class_iri = S223.DuvSensor
    observes: PropertyReference

    def __init__(self, config: dict[str, Any] = {}, **kwargs: Any) -> None:
        _sensor_kwargs, _property_kwargs = split_kwargs(kwargs)
        _property_kwargs.setdefault("ofMedium", Light.Visible)

        observed_property = Duv(
            label="observed_property",
            **_property_kwargs,
        )
        _sensor_kwargs["observed_property"] = observed_property

        super().__init__(config=config, **_sensor_kwargs)
