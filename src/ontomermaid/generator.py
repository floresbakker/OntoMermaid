import datetime
import logging
from importlib.resources import files

from pyshacl import shacl_rules
from rdflib import RDF, Dataset, Literal, Namespace, URIRef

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


def _apply_rules(data, shapes, status_query, **options):
    for _ in range(MAX_ITERATIONS):
        shacl_rules(data_graph=data, shacl_graph=shapes, shacl_graph_format="trig",
                    advanced=True, inplace=True, inference=None, **options)
        if data.query(status_query).askAnswer:
            return
    raise RuntimeError(f"Not finished processing after {MAX_ITERATIONS} iterations")


def generate(ontology, *, document_namespace, graph, visualized_object="ontology",
             notation_type="", language="en", include=()):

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
    raise RuntimeError("No HTML document containing a Mermaid diagram could be generated.")
