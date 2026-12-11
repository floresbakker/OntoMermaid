"""Kiesbare componenten per object: waarde voor mermaid:include -> label."""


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
    "concept": {
        "conceptscheme": "Concept scheme", "concept": "Concept",
        **_same("broader", "narrower", "related", "broader transitive",
                "narrower transitive", "broad match", "narrow match",
                "related match", "close match", "exact match"),
    },
    "graph": {"rdf type": "rdf:type", "other predicate": "Other predicates"},
    "shape": {
        "nodeshape": "Node shape",
        **_same("property shape", "constraint", "sparql constraint",
                "sparql-based constraint component", "sparql function",
                "sparql rule", "triple rule", "node expression", "parameter"),
    },
}
