"""Components that can be visualized in OntoMermaid"""


def _same(*names):
    return {n: n[0].upper() + n[1:] for n in names}


COMPONENTS = {
    "ontology": {
        "conceptscheme": "Concept scheme", "concept": "Concept", "class": "Class",
        "object property": "Object property", "datatype property": "Datatype property",
        "rdf property": "RDF property", "subproperty": "Subproperty",
        "equivalent property": "Equivalent property", "datatype": "Datatype",
        "named individual": "Named individual",
    },
    # Keys are the local names of the SKOS terms; the vocabulary matches them on these keys.
    "concept": {
        "ConceptScheme": "Concept scheme", "Concept": "Concept",
        "broader": "Broader", "narrower": "Narrower", "related": "Related",
        "broaderTransitive": "Broader transitive", "narrowerTransitive": "Narrower transitive",
        "broadMatch": "Broad match", "narrowMatch": "Narrow match",
        "relatedMatch": "Related match", "closeMatch": "Close match", "exactMatch": "Exact match",
    },
    "graph": {"rdf type": "rdf:type", "other predicate": "Other predicates"},
    "shape": {
        "nodeshape": "Node shape",
        **_same("property shape", "constraint", "sparql constraint",
                "sparql-based constraint component", "sparql function",
                "sparql rule", "triple rule", "node expression", "parameter"),
    },
}