"""bob.core.dump() writes Turtle that parses back to the same triples.

The other tests no longer dump their graphs (use ``pytest --ttl`` to see
them), so this keeps ``dump()`` and its Turtle clean-up covered.
"""

from io import StringIO

from rdflib import Graph, URIRef
from rdflib.compare import isomorphic

from bob.core import (
    Connection,
    Equipment,
    InletConnectionPoint,
    data_graph,
    dump,
)
from bob.enum import Air

from .header import ttl_test_header


def build_model():
    d1 = Equipment(label="d1")
    cp1 = InletConnectionPoint(d1, hasMedium=Air)
    c = Connection(hasMedium=Air)
    c >> cp1


def parsed(text: str) -> Graph:
    return Graph().parse(data=text, format="turtle")


def test_dump_to_file(tmp_path):
    build_model()
    target = tmp_path / "model.ttl"

    dump(filename=str(target), header=ttl_test_header("model"))

    text = target.read_text(encoding="UTF-8")
    assert text.startswith("# baseURI: ")
    g = parsed(text)
    # the header only adds the ontology declaration
    g.remove((URIRef("http://data.ashrae.org/standard223/1.0/data/model"), None, None))
    assert len(data_graph) > 0
    assert isomorphic(g, data_graph)


def test_dump_to_stream():
    build_model()
    out = StringIO()

    dump(file=out)

    assert isomorphic(parsed(out.getvalue()), data_graph)
