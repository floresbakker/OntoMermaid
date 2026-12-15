"""The core of OntoMermaid, independent of Flask."""
import datetime
import logging
from importlib.resources import files

from rdflib import RDF, Dataset, Literal, Namespace, URIRef
from pyshacl import shacl_rules

# With pyshacl-turbo + rdflib-turbo installed, these imports load the turbo
# versions automatically. Set TURBO_ALIAS=0 to force classic pySHACL.

# html5rdf triggers unnecessary warnings
logging.getLogger("html5rdf").setLevel(logging.CRITICAL)
logging.getLogger("rdflib").setLevel(logging.CRITICAL)

DCT = Namespace("http://purl.org/dc/terms/")
MERMAID = Namespace("https://mermaid.org/ontomermaid/model/def/")

VOCABULARIES = {
    "ontology": "mermaidOntology.trig",
    "graph": "mermaidGraph.trig",
    "concept": "mermaidConcept.trig",
    "shape": "mermaidShape.trig",
}
MAX_ITERATIONS = 100


def _read(folder, name):
    return files("ontomermaid").joinpath(folder, name).read_text(encoding="utf-8")


def _skolemize(data):
    """Replace blank nodes in every graph (default and named) by IRIs.

    Needed for both engines:
    - turbo follows the SPARQL spec: STR() of a blank node is an error, so
      BIND(STR(?bnode) ...) stays unbound and the rules never converge;
    - classic pySHACL fails on blank nodes as SPARQL function parameters
      (https://github.com/RDFLib/pySHACL/issues/344).
    function:isBlank() recognises the resulting well-known genid IRIs.
    Dataset.skolemize() flattens all graphs into one, so we do it per graph.
    """
    for graph in list(data.graphs()):
        skolemized = graph.skolemize()
        graph.remove((None, None, None))
        graph += skolemized


def _apply_rules(data, shapes, status_query, **options):
    """Apply the SHACL rules until the ASK query returns True."""
    for _ in range(MAX_ITERATIONS):
        shacl_rules(data_graph=data, shacl_graph=shapes, shacl_graph_format="trig",
                    advanced=True, inplace=True, inference=None, **options)
        if data.query(status_query).askAnswer:
            return
    raise RuntimeError(f"Not finished after {MAX_ITERATIONS} iterations")


def generate(ontology, *, document_namespace, graph, visualized_object="ontology",
             notation_type="", language="en", include=()):
    """Return (html, dataset) for an ontology in Turtle/TriG."""
    if graph.startswith("_:"):
        raise ValueError("Blank nodes are not supported as graph identifiers. "
                         "Please provide a valid IRI.")
    if visualized_object not in VOCABULARIES:
        raise ValueError(f"Unknown object type: {visualized_object!r}")
    vocabulary = _read("specification", VOCABULARIES[visualized_object])

    data = Dataset(default_union=True)
    doc = Namespace(document_namespace)
    data.bind("mermaid", MERMAID)
    data.bind("doc", doc)

    generation = doc[hash(ontology + str(datetime.datetime.now()))]
    data.add((generation, RDF.type, MERMAID.Generation))
    data.add((generation, MERMAID.documentNamespace, Literal(document_namespace)))
    data.add((generation, MERMAID.graph, URIRef(graph)))
    data.add((generation, MERMAID.notationType, Literal(notation_type)))
    data.add((generation, MERMAID.language, Literal(language)))
    data.add((generation, MERMAID.object, Literal(visualized_object)))
    for component in include:
        data.add((generation, MERMAID.include, Literal(component)))

    data.parse(data=vocabulary, format="trig")
    data.parse(data=ontology, format="trig")
    if visualized_object == "concept":
        # Labels (per language) of the SKOS relations, shown on the arrows
        data.parse(data=_read("specification", "skos-labels.trig"), format="trig")
    _skolemize(data)
    for result in data.query(_read("queries", "ontologyQuery.rq")):
        data.add((generation, DCT.subject, URIRef(result.ontology)))

    _apply_rules(data, vocabulary, _read("queries", "mermaidStatusQuery.rq"),
                 iterate_rules=False)

    html_vocabulary = _read("specification", "html - core.trig")
    data.parse(data=html_vocabulary, format="trig")
    data.parse(data=_read("specification", "dom - core.trig"), format="trig")
    _apply_rules(data, html_vocabulary, _read("queries", "htmlStatusQuery.rq"))

    for row in data.query(_read("queries", "htmlResultQuery.rq")):
        return str(row.fragment), data
    raise RuntimeError("No HTML was generated")
