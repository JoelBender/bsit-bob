from rdflib import Literal

from bob.enum import ProtocolEnum
from bob.properties.network import Mbit_per_seconds

from ..core import (
    BOB,
    P223,
    S223,
    BidirectionalConnectionPoint,
    Connection,
    ConnectionPoint,
    InletConnectionPoint,
    OutletConnectionPoint,
)
from ..enum import RF, InfraredSignal, PowerAndSignal, Signal

_namespace = BOB


# === Signals of any kind, such as a video input


class SignalConnectionPoint(ConnectionPoint):
    hasMedium = Signal


class SignalInletConnectionPoint(InletConnectionPoint, SignalConnectionPoint):
    _class_iri = S223.InletConnectionPoint


class SignalOutletConnectionPoint(OutletConnectionPoint, SignalConnectionPoint):
    _class_iri = S223.OutletConnectionPoint


# === Networks - RS485


class RS485Connection(Connection):
    hasMedium = Signal.RS485
    _class_iri = S223.Connection


class RS485ConnectionPoint(ConnectionPoint):
    _attr_uriref = {"hasProtocol": P223.hasProtocol}

    hasMedium = Signal.RS485
    hasProtocol: ProtocolEnum


class RS485BidirectionalConnectionPoint(
    BidirectionalConnectionPoint, RS485ConnectionPoint,
):
    _class_iri = S223.BidirectionalConnectionPoint


# === Networks - Ethernet


class EthernetConnection(Connection):
    hasMedium = Signal.WiredEthernet
    _class_iri = S223.Connection


class EthernetConnectionPoint(ConnectionPoint):
    _attr_uriref = {
        "hasProtocol": P223.hasProtocol,
        "data_rate": P223.data_rate,
        "vlan": P223.VLAN,
    }
    hasMedium = Signal.WiredEthernet
    hasProtocol: ProtocolEnum
    data_rate: Mbit_per_seconds
    vlan: Literal


class EthernetBidirectionalConnectionPoint(
    BidirectionalConnectionPoint, EthernetConnectionPoint,
):
    _class_iri = S223.BidirectionalConnectionPoint


class EthernetInletConnectionPoint(InletConnectionPoint, EthernetConnectionPoint):
    _class_iri = S223.InletConnectionPoint


class EthernetOutletConnectionPoint(OutletConnectionPoint, EthernetConnectionPoint):
    _class_iri = S223.OutletConnectionPoint


# === Networks - Ethernet over optical fiber


class FiberEthernetConnectionPoint(ConnectionPoint):
    _class_iri = BOB.FiberEthernetConnectionPoint
    hasMedium = InfraredSignal.FiberEthernet


class FiberEthernetInletConnectionPoint(InletConnectionPoint, FiberEthernetConnectionPoint):
    _class_iri = S223.InletConnectionPoint


class FiberEthernetOutletConnectionPoint(OutletConnectionPoint, FiberEthernetConnectionPoint):
    _class_iri = S223.OutletConnectionPoint


# === USB


class USBConnectionPoint(ConnectionPoint):
    _class_iri = BOB.USBConnectionPoint
    hasMedium = Signal.USB


class USBInletConnectionPoint(InletConnectionPoint, USBConnectionPoint):
    _class_iri = S223.InletConnectionPoint


class USBOutletConnectionPoint(OutletConnectionPoint, USBConnectionPoint):
    _class_iri = S223.OutletConnectionPoint


# === Radio frequency (for example, coaxial cable to an antenna or a TV)


class RFConnectionPoint(ConnectionPoint):
    _class_iri = BOB.RFConnectionPoint
    hasMedium = RF


class RFInletConnectionPoint(InletConnectionPoint, RFConnectionPoint):
    _class_iri = S223.InletConnectionPoint


class RFOutletConnectionPoint(OutletConnectionPoint, RFConnectionPoint):
    _class_iri = S223.OutletConnectionPoint


# === Networks - PoE


class PoEConnection(Connection):
    hasMedium = PowerAndSignal.PoE
    _class_iri = S223.Connection


class PoEConnectionPoint(ConnectionPoint):
    _attr_uriref = {
        "hasProtocol": P223.hasProtocol,
        "data_rate": P223.data_rate,
        "vlan": BOB.VLAN,
    }
    hasMedium = PowerAndSignal.PoE
    hasProtocol: ProtocolEnum
    data_rate: Mbit_per_seconds
    vlan: Literal


class PoEBidirectionalConnectionPoint(BidirectionalConnectionPoint, PoEConnectionPoint):
    _class_iri = S223.BidirectionalConnectionPoint
