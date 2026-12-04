from ..core import BOB, QUANTITYKIND, UNIT, QuantifiableObservableProperty

_namespace = BOB


class Brightness(QuantifiableObservableProperty):
    hasQuantityKind = QUANTITYKIND.Illuminance
    hasUnit = UNIT.LUX


class RelativeLuminousFlux(QuantifiableObservableProperty):
    hasQuantityKind = QUANTITYKIND.RelativeLuminousFlux
    hasUnit = UNIT.PERCENT


class CorrelatedColorTemperature(QuantifiableObservableProperty):
    """The color appearance of white light, as the temperature of the
    black-body radiator it most resembles.
    """

    _class_iri = BOB.CorrelatedColorTemperature
    hasQuantityKind = QUANTITYKIND.CorrelatedColorTemperature
    hasUnit = UNIT.K
