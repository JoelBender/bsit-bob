"""Objects built by bob classes carry the s223 class they stand for.

Each row names a bob class, the s223 class its objects must be typed with,
and (when the class needs more than a label) how to build one.  A bob object
is typed with every ``_class_iri`` along its class's MRO, so the check is on
the ``rdf:type`` triples in the data graph, not on ``_class_iri`` alone.

Enumeration kinds are not listed: bob models them as instances that live in
the schema graph, not as objects in the data graph.
"""

from collections.abc import Callable

import pytest
from rdflib import RDF, URIRef

from bob.connections.air import AirConnection, CompressedAirConnection, Duct
from bob.connections.electricity import (
    Conductor,
    ElectricalConnection,
    Electricity_480VLL_3Ph_60HzConnection,
)
from bob.connections.liquid import (
    ChilledWaterConnection,
    CondensateConnection,
    CondenserConnection,
    Glycol15PercentConnection,
    Glycol30PercentConnection,
    HotWaterConnection,
    MixedWaterConnection,
    SteamConnection,
    WaterConnection,
)
from bob.connections.naturalgas import NaturalGasConnection
from bob.connections.pipe import Pipe
from bob.connections.refrigerant import RefrigerantConnection
from bob.core import (
    G36,
    S223,
    UNIT,
    ActuatableProperty,
    BidirectionalConnectionPoint,
    Connection,
    DomainSpace,
    EnumerableProperty,
    EnumeratedActuatableProperty,
    EnumeratedObservableProperty,
    Equipment,
    InletConnectionPoint,
    Junction,
    Node,
    ObservableProperty,
    OutletConnectionPoint,
    PhysicalSpace,
    Property,
    QuantifiableActuatableProperty,
    QuantifiableObservableProperty,
    QuantifiableProperty,
    System,
    Zone,
    ZoneGroup,
    data_graph,
)
from bob.enum import Air, Electricity
from bob.equipment.appliance.computer import (
    Computer,
    ComputerPrinter,
    CopyMachine,
    PersonalComputer,
    ServerComputer,
)
from bob.equipment.appliance.conveyance import Elevator, Escalator
from bob.equipment.appliance.display import ElectronicDisplay, Monitor, Television
from bob.equipment.appliance.kitchen import (
    CoffeeMaker,
    Dishwasher,
    ElectricCooktop,
    ElectricOven,
    ElectricWaterDispenser,
    Freezer,
    IceMaker,
    MicrowaveOven,
    Refrigerator,
)
from bob.equipment.appliance.laundry import ClothesWasher, ElectricClothesDryer
from bob.equipment.architectural.door import Door
from bob.equipment.architectural.window import Window, WindowShade
from bob.equipment.control.controller import Controller
from bob.equipment.electricity.converter import (
    ElectricEnergyConverter,
    ElectricEnergyDCDCConverter,
    ElectricEnergyInverter,
    ElectricEnergyTransformer,
)
from bob.equipment.electricity.distribution import ElectricityBreaker, ElectricityOutlet
from bob.equipment.electricity.generation import Battery, Generator, PhotovoltaicModule, Turbine
from bob.equipment.electricity.meter import ElectricityMeter, ThreePhaseElectricalMeter
from bob.equipment.electricity.motor import Motor
from bob.equipment.electricity.vfd import VariableFrequencyDrive
from bob.equipment import g36
from bob.equipment.hvac.actuator import Actuator
from bob.equipment.hvac.airflowstation import AirFlowMonitor
from bob.equipment.hvac.airhandlingunit import AirHandlingUnit
from bob.equipment.hvac.boiler import Boiler
from bob.equipment.hvac.chilledbeam import ChilledBeam
from bob.equipment.hvac.chiller import Chiller
from bob.equipment.hvac.coil import (
    ChilledWaterCoil,
    Coil,
    CoolingCoil,
    DXCoolingCoil,
    ElectricalHeatingCoil,
    ElectricResistanceElement,
    HeatingCoil,
    HotWaterCoil,
    ImmersedResistanceHeaterElement,
    RadiantHeater,
)
from bob.equipment.hvac.compressor import Compressor
from bob.equipment.hvac.coolingtower import CoolingTower
from bob.equipment.hvac.damper import Damper
from bob.equipment.hvac.fan import Fan
from bob.equipment.hvac.fancoil import FanCoilUnit
from bob.equipment.hvac.filter import Filter
from bob.equipment.hvac.fumehood import FumeHood
from bob.equipment.hvac.furnace import Furnace
from bob.equipment.hvac.heatexchanger import AirHeatExchanger, HydronicHeatExchanger
from bob.equipment.hvac.heatpump import (
    AirToAirHeatPump,
    GroundToAirHeatPump,
    HeatPump,
    WaterToAirHeatPump,
    WaterToWaterHeatPump,
)
from bob.equipment.hvac.humidifier import Humidifier
from bob.equipment.hvac.pump import Pump
from bob.equipment.hvac.radiator import Radiator
from bob.equipment.hvac.solar import SolarThermalCollector
from bob.equipment.hvac.stats import Humidistat, Thermostat
from bob.equipment.hvac.thermalstorage import ThermalEnergyStorageUnit
from bob.equipment.hvac.valve import (
    ThreeWayValve,
    ThreeWayValveDiverting,
    ThreeWayValveMixing,
    TwoWayValve,
    Valve,
)
from bob.equipment.hvac.vav import (
    DualDuctTerminal,
    FanPoweredTerminal,
    SingleDuctTerminal,
    TerminalUnit,
)
from bob.equipment.lighting.light import Luminaire
from bob.equipment.network.outlet import (
    FiberEthernetOutlet,
    RFOutlet,
    USBOutlet,
    WiredEthernetOutlet,
)
from bob.equipment.network.switch import EthernetSwitch, PowerOverEthernetSwitch
from bob.equipment.plumbing.fixture import Bathtub, FlushToilet, Shower, Sink, WaterOutlet
from bob.equipment.plumbing.valve import Drain, Faucet
from bob.externalreference.bacnet import BACnetExternalReference
from bob.functions import Function
from bob.producer import g36 as g36_producer
from bob.sensor.electricity import ElectricCurrentSensor, VoltageSensor
from bob.sensor.flow import AirFlowSensor, FlowSensor, WaterFlowSensor
from bob.sensor.gas import CO2Sensor, ConcentrationSensor
from bob.sensor.humidity import HumiditySensor
from bob.sensor.light import (
    CorrelatedColorTemperatureSensor,
    DaylightSensor,
    DuvSensor,
    IlluminanceSensor,
    LightSensor,
)
from bob.sensor.motion import (
    OccupancySensor,
    OccupantCountSensor,
    OccupantMotionSensor,
    OccupantPresenceSensor,
)
from bob.sensor.particle import ParticulateSensor
from bob.sensor.pressure import GaugePressureSensor, PressureSensor
from bob.sensor.sensor import Sensor
from bob.sensor.temperature import TemperatureSensor
from bob.space.physical import OutdoorPhysicalSpace


def label_of(cls: type[Node]) -> str:
    return f"test-{cls.__name__}"


def connection_point(cls: type[Node]) -> Callable[[], Node]:
    """Connection points need the thing they belong to."""
    return lambda: cls(Equipment(label="owner"), label=label_of(cls), hasMedium=Air)


def with_kwargs(cls: type[Node], **kwargs) -> Callable[[], Node]:
    return lambda: cls(label=label_of(cls), **kwargs)


def _name(cls: type[Node]) -> str:
    """The class name, qualified for the g36 classes that share s223 names."""
    g36_modules = (g36.__name__, g36_producer.__name__)
    return f"g36.{cls.__name__}" if cls.__module__ in g36_modules else cls.__name__


def row(cls: type[Node], iri: URIRef, build: Callable[[], Node] | None = None, **marks):
    return pytest.param(
        build or with_kwargs(cls),
        iri,
        id=_name(cls),
        **marks,
    )


def also(cls: type[Node], iri: URIRef, build: Callable[[], Node] | None = None):
    """A standard ancestor (or variant parent) type the objects must also carry."""
    return pytest.param(build or with_kwargs(cls), iri, id=f"{_name(cls)}-{iri.split('#')[-1]}")


# classes with the same name as their s223 class
SAME_NAMED = [
    row(ActuatableProperty, S223.ActuatableProperty),
    row(Actuator, S223.Actuator),
    row(AirHandlingUnit, S223.AirHandlingUnit),
    row(AirHeatExchanger, S223.AirHeatExchanger),
    row(AirToAirHeatPump, S223.AirToAirHeatPump),
    row(BACnetExternalReference, S223.BACnetExternalReference),
    row(Bathtub, S223.Bathtub),
    row(Battery, S223.Battery),
    row(BidirectionalConnectionPoint, S223.BidirectionalConnectionPoint, connection_point(BidirectionalConnectionPoint)),
    row(Boiler, S223.Boiler),
    row(ChilledBeam, S223.ChilledBeam),
    row(Chiller, S223.Chiller),
    row(ClothesWasher, S223.ClothesWasher),
    row(CoffeeMaker, S223.CoffeeMaker),
    row(Coil, S223.Coil),
    row(Compressor, S223.Compressor),
    row(Computer, S223.Computer),
    row(ComputerPrinter, S223.ComputerPrinter),
    row(ConcentrationSensor, S223.ConcentrationSensor),
    row(Conductor, S223.Conductor),
    row(Connection, S223.Connection),
    row(Controller, S223.Controller),
    row(CoolingCoil, S223.CoolingCoil),
    row(CoolingTower, S223.CoolingTower),
    row(CopyMachine, S223.CopyMachine),
    row(CorrelatedColorTemperatureSensor, S223.CorrelatedColorTemperatureSensor),
    row(Damper, S223.Damper),
    row(Dishwasher, S223.Dishwasher),
    row(DomainSpace, S223.DomainSpace),
    row(Door, S223.Door),
    row(Drain, S223.Drain),
    row(DualDuctTerminal, S223.DualDuctTerminal),
    row(Duct, S223.Duct),
    row(DuvSensor, S223.DuvSensor),
    row(ElectricClothesDryer, S223.ElectricClothesDryer),
    row(ElectricCooktop, S223.ElectricCooktop),
    row(ElectricCurrentSensor, S223.ElectricCurrentSensor),
    row(ElectricEnergyConverter, S223.ElectricEnergyConverter),
    row(ElectricEnergyDCDCConverter, S223.ElectricEnergyDCDCConverter),
    row(ElectricEnergyInverter, S223.ElectricEnergyInverter),
    row(ElectricEnergyTransformer, S223.ElectricEnergyTransformer),
    row(ElectricResistanceElement, S223.ElectricResistanceElement),
    row(ElectricityBreaker, S223.ElectricityBreaker),
    row(ElectricityMeter, S223.ElectricityMeter),
    row(ElectricityOutlet, S223.ElectricityOutlet),
    row(ElectricOven, S223.ElectricOven),
    row(ElectricWaterDispenser, S223.ElectricWaterDispenser),
    row(ElectronicDisplay, S223.ElectronicDisplay),
    row(Elevator, S223.Elevator),
    row(EnumerableProperty, S223.EnumerableProperty),
    row(EnumeratedActuatableProperty, S223.EnumeratedActuatableProperty),
    row(EnumeratedObservableProperty, S223.EnumeratedObservableProperty),
    row(Equipment, S223.Equipment),
    row(Escalator, S223.Escalator),
    row(EthernetSwitch, S223.EthernetSwitch, with_kwargs(EthernetSwitch, ports=2, data_rate=1000)),
    row(Fan, S223.Fan),
    row(FanCoilUnit, S223.FanCoilUnit),
    row(FanPoweredTerminal, S223.FanPoweredTerminal),
    row(Faucet, S223.Faucet),
    row(FiberEthernetOutlet, S223.FiberEthernetOutlet),
    row(Filter, S223.Filter),
    row(FlowSensor, S223.FlowSensor),
    row(FlushToilet, S223.FlushToilet),
    row(Freezer, S223.Freezer),
    row(FumeHood, S223.FumeHood),
    row(Function, S223.Function),
    row(Furnace, S223.Furnace),
    row(g36.ChilledWaterCoil, G36.ChilledWaterCoil),
    row(g36.ChilledWaterValve, G36.ChilledWaterValve),
    row(g36.Damper, G36.Damper),
    row(g36.ElectricHeatingCoil, G36.ElectricHeatingCoil),
    row(g36.Fan, G36.Fan),
    row(g36.FanWithVFD, G36.FanWithVFD),
    row(g36.HotWaterCoil, G36.HotWaterCoil),
    row(g36.HotWaterValve, G36.HotWaterValve),
    row(g36.TwoPositionDamper, G36.TwoPositionDamper),
    row(g36_producer.Zone, G36.Zone),
    row(g36_producer.ZoneGroup, G36.ZoneGroup),
    row(GaugePressureSensor, S223.GaugePressureSensor, with_kwargs(GaugePressureSensor, hasUnit=UNIT.PA, ofMedium=Air)),
    row(Generator, S223.Generator),
    row(GroundToAirHeatPump, S223.GroundToAirHeatPump),
    row(HeatPump, S223.HeatPump),
    row(HeatingCoil, S223.HeatingCoil),
    row(Humidifier, S223.Humidifier),
    row(Humidistat, S223.Humidistat),
    row(HumiditySensor, S223.HumiditySensor, with_kwargs(HumiditySensor, ofMedium=Air)),
    row(HydronicHeatExchanger, S223.HydronicHeatExchanger),
    row(IceMaker, S223.IceMaker),
    row(IlluminanceSensor, S223.IlluminanceSensor),
    row(InletConnectionPoint, S223.InletConnectionPoint, connection_point(InletConnectionPoint)),
    row(Junction, S223.Junction),
    row(LightSensor, S223.LightSensor),
    row(Luminaire, S223.Luminaire),
    row(MicrowaveOven, S223.MicrowaveOven),
    row(Monitor, S223.Monitor),
    row(Motor, S223.Motor),
    row(ObservableProperty, S223.ObservableProperty),
    row(OccupancySensor, S223.OccupancySensor),
    row(OccupantCountSensor, S223.OccupantCountSensor),
    row(OccupantMotionSensor, S223.OccupantMotionSensor),
    row(OccupantPresenceSensor, S223.OccupantPresenceSensor),
    row(OutdoorPhysicalSpace, S223.OutdoorPhysicalSpace),
    row(OutletConnectionPoint, S223.OutletConnectionPoint, connection_point(OutletConnectionPoint)),
    row(ParticulateSensor, S223.ParticulateSensor),
    row(PersonalComputer, S223.PersonalComputer),
    row(PhotovoltaicModule, S223.PhotovoltaicModule),
    row(PhysicalSpace, S223.PhysicalSpace),
    row(Pipe, S223.Pipe),
    row(
        PowerOverEthernetSwitch,
        S223.PowerOverEthernetSwitch,
        with_kwargs(PowerOverEthernetSwitch, ports=2, data_rate=1000),
    ),
    row(PressureSensor, S223.PressureSensor, with_kwargs(PressureSensor, hasUnit=UNIT.PA, ofMedium=Air)),
    row(Property, S223.Property),
    row(Pump, S223.Pump),
    row(QuantifiableActuatableProperty, S223.QuantifiableActuatableProperty),
    row(QuantifiableObservableProperty, S223.QuantifiableObservableProperty),
    row(QuantifiableProperty, S223.QuantifiableProperty),
    row(RadiantHeater, S223.RadiantHeater),
    row(Radiator, S223.Radiator),
    row(Refrigerator, S223.Refrigerator),
    row(RFOutlet, S223.RFOutlet),
    row(Sensor, S223.Sensor),
    row(ServerComputer, S223.ServerComputer),
    row(Shower, S223.Shower),
    row(SingleDuctTerminal, S223.SingleDuctTerminal),
    row(Sink, S223.Sink),
    row(SolarThermalCollector, S223.SolarThermalCollector),
    row(System, S223.System),
    row(Television, S223.Television),
    row(TemperatureSensor, S223.TemperatureSensor, with_kwargs(TemperatureSensor, ofMedium=Air)),
    row(TerminalUnit, S223.TerminalUnit),
    row(ThermalEnergyStorageUnit, S223.ThermalEnergyStorageUnit),
    row(Thermostat, S223.Thermostat),
    row(ThreeWayValve, S223.ThreeWayValve),
    row(Turbine, S223.Turbine),
    row(TwoWayValve, S223.TwoWayValve),
    row(USBOutlet, S223.USBOutlet),
    row(Valve, S223.Valve),
    row(VariableFrequencyDrive, S223.VariableFrequencyDrive),
    row(VoltageSensor, S223.VoltageSensor),
    row(WaterOutlet, S223.WaterOutlet),
    row(WaterToAirHeatPump, S223.WaterToAirHeatPump),
    row(WaterToWaterHeatPump, S223.WaterToWaterHeatPump),
    row(Window, S223.Window),
    row(WindowShade, S223.WindowShade),
    row(WiredEthernetOutlet, S223.WiredEthernetOutlet),
    row(Zone, S223.Zone),
    row(ZoneGroup, S223.ZoneGroup),
]

# standard types that objects of subclasses and variants must also carry
ANCESTORS = [
    also(OccupantMotionSensor, S223.OccupancySensor),
    also(OccupantPresenceSensor, S223.OccupancySensor),
    also(AirFlowSensor, S223.FlowSensor),
    also(WaterFlowSensor, S223.FlowSensor),
    also(AirFlowMonitor, S223.FlowSensor),
    also(AirFlowMonitor, S223.Sensor),
    also(CO2Sensor, S223.ConcentrationSensor),
    also(DaylightSensor, S223.LightSensor),
    also(AirToAirHeatPump, S223.HeatPump),
    also(GroundToAirHeatPump, S223.HeatPump),
    also(WaterToAirHeatPump, S223.HeatPump),
    also(WaterToWaterHeatPump, S223.HeatPump),
    also(SingleDuctTerminal, S223.TerminalUnit),
    also(FanPoweredTerminal, S223.TerminalUnit),
    also(DualDuctTerminal, S223.TerminalUnit),
    also(ElectricEnergyDCDCConverter, S223.ElectricEnergyConverter),
    also(ElectricEnergyInverter, S223.ElectricEnergyConverter),
    also(ElectricEnergyTransformer, S223.ElectricEnergyConverter),
    also(PersonalComputer, S223.Computer),
    also(ServerComputer, S223.Computer),
    also(Monitor, S223.ElectronicDisplay),
    also(Television, S223.ElectronicDisplay),
    also(MicrowaveOven, S223.ElectricOven),
    also(AirConnection, S223.Duct),
    also(WaterConnection, S223.Pipe),
    also(HotWaterConnection, S223.Pipe),
    also(MixedWaterConnection, S223.Pipe),
    also(SteamConnection, S223.Pipe),
    also(ChilledWaterConnection, S223.Pipe),
    also(CondensateConnection, S223.Pipe),
    also(CondenserConnection, S223.Pipe),
    also(Glycol15PercentConnection, S223.Pipe),
    also(Glycol30PercentConnection, S223.Pipe),
    also(RefrigerantConnection, S223.Pipe),
    also(NaturalGasConnection, S223.Pipe),
    also(CompressedAirConnection, S223.Pipe),
    also(ThreeWayValveMixing, S223.ThreeWayValve),
    also(ThreeWayValveDiverting, S223.ThreeWayValve),
    also(DXCoolingCoil, S223.CoolingCoil),
    also(ChilledWaterCoil, S223.CoolingCoil),
    also(HotWaterCoil, S223.HeatingCoil),
    also(ElectricalHeatingCoil, S223.ElectricResistanceElement),
    also(ImmersedResistanceHeaterElement, S223.ElectricResistanceElement),
    also(g36.FanWithVFD, G36.Fan),
    also(g36_producer.ZoneGroup, S223.ZoneGroup),
    also(g36_producer.Zone, S223.Zone),
    also(ElectricalConnection, S223.Conductor),
    also(Electricity_480VLL_3Ph_60HzConnection, S223.Conductor),
    also(
        ThreePhaseElectricalMeter,
        S223.ElectricityMeter,
        with_kwargs(ThreePhaseElectricalMeter, medium=Electricity),
    ),
]


@pytest.mark.parametrize(("build", "iri"), SAME_NAMED + ANCESTORS)
def test_objects_carry_s223_class(build, iri):
    node = build()
    assert (node._node_iri, RDF.type, iri) in data_graph
