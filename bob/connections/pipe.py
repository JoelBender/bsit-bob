from ..core import BOB, S223, Connection

_namespace = BOB


class Pipe(Connection):
    """A connection that carries a liquid or a gas, such as water, steam,
    refrigerant, natural gas or compressed air.
    """

    _class_iri = S223.Pipe
