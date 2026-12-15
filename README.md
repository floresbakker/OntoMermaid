# About

**OntoMermaid**: *see what your ontology is saying*.

A family of RDF-based vocabularies for translating OWL ontologies, SKOS concepts, SHACL shapes, and RDF graphs into the [Mermaid diagram language](https://mermaid.js.org/). Simply provide your semantic models as input, and the SHACL-based OntoMermaid engine will generate an HTML document containing a visual depiction of your data.

It includes a Python package to generate diagrams locally. Alternatively, you can integrate the OntoMermaid vocabularies directly into your preferred triple store and SHACL engine to generate diagrams within your existing semantic web stack.


## Ontology

![An example of a Mermaid diagram of an owl ontology](/examples/ExampleOntology.jpg)

## Concept

![An example of a Mermaid diagram of SKOS concepts](/examples/ExampleConcept.jpg)

## Graph

![An example of a Mermaid diagram of a RDF-based graph](/examples/ExampleGraph.jpg)

## Shape

![An example of a Mermaid diagram of SHACL shapes](/examples/ExampleShape.jpg)

## Status

Unstable, no release yet. Permanent beta. Work in progress.

## Abstract

The RDF-based vocabularies of OntoMermaid can express OWL ontologies, SKOS concepts, SHACL shapes and RDF graphs into the visual language of Mermaid diagram language. Simply input your OWL ontology, SKOS concepts, SHACL shapes and RDF graphs and let the SHACL-based OntoMermaid generate a HTML document with a visual depiction of your input.

OntoMermaid is able to show complex logical structures in OWL, SKOS, SHACL and RDF-based graphs, making them more accessible to a wider audience. It does so through a number of RDF-based vocabularies, which contain both OWL classes and properties as well as SHACL rules. The idea is that software, with its code, logic, GUI and the like, is just as well data that can be expressed in an interoperable and semantic way. No vendor lock-in and no expert lock-in for some random programming language, just RDF and SPARQL. Maintenance and further development of the software become less cumbersome and more joyful.

![overview](/Overview.jpg)

## Introduction
Ontologies play a vital role in knowledge representation and reasoning within various domains. OWL, a standard ontology language, offers a powerful and expressive framework for defining ontological structures. SKOS offers a vocabulary to model concept schemes and concepts. SHACL offers both validation models as well as execution models. Data can reside in complex graphs. However, the complexity of these ontologies can be a barrier to comprehension for many stakeholders, especially those without a deep understanding of formal logic or ontology engineering. This challenge has inspired the development of an RDF-based vocabulary that translates these ontologies into Mermaid diagrams, known for their intuitive and visually appealing representation of complex relationships. In this readme, we introduce this innovative approach and discuss its potential to bridge the gap between ontology experts and non-experts, making ontological knowledge more accessible and comprehensible.

## Background
The development of ontologies has grown in significance across diverse fields, from bioinformatics to the semantic web, due to their capacity to model and organize complex knowledge structures. OWL, SKOS, SHACL and RDF as semantic web standards, offer together a robust framework for defining ontological concepts, relationships, and axioms. On the other hand, Mermaid is a versatile diagramming language renowned for its capacity to create visually engaging and easily interpretable diagrams. The fusion of these two paradigms aims to harness the formal power of RDF, OWL, SKOS, and SHACL for ontology engineering while making it more user-friendly through visualization in Mermaid diagrams. This innovation stands at the intersection of knowledge representation, ontology engineering, and visual communication, promising to enhance the efficiency and accessibility of ontology development and application.

## Objective
The primary objective of the RDF-based OntoMermaid vocabulary is to facilitate the translation of OWL ontologies, SKOS concepts, SHACL shapes and RDF-based graphs into Mermaid diagrams, resulting in a visually comprehensible representation of complex knowledge structures. By doing so, it aims to address the challenge of making ontological knowledge accessible to a broader audience, including domain experts, decision-makers, and non-experts. Furthermore, this vocabulary seeks to enhance the semantic richness of Mermaid diagrams by embedding RDF metadata, thus enabling semantic annotation and enabling the integration of ontological knowledge with the broader Semantic Web ecosystem. This research endeavors to promote efficient ontology representation, fostering knowledge sharing, and supporting various applications where ontologies play a crucial role.

## Audience
This work is intended for a diverse audience, encompassing ontology engineers, domain experts, data scientists, knowledge managers, and anyone interested in knowledge representation and visualization. Ontology engineers will find in this vocabulary a novel tool for translating complex ontological structures into visually intuitive diagrams. Domain experts and decision-makers will benefit from the enhanced accessibility and clarity of knowledge representations, aiding in informed decision-making. Data scientists and knowledge managers can use this approach to bridge the gap between domain-specific ontologies and data visualization, improving data integration and interpretation. In summary, this research addresses a wide range of stakeholders and contributes to the democratization of ontology usage and understanding across different fields.

## Ontology of OntoMermaid

The ontology of OntoMermaid consists of rules to visualize ontology components, expressed in SHACL NodeShapes . 

It has NodeShapes for the following ontology components:

1. An atomic class (owl:Class or rdfs:Class)
2. A restriction class with the property owl:allValuesFrom
3. A restriction class with the property owl:someValuesFrom
4. A restriction class with the property owl:hasValue
5. A restriction class with the property owl:cardinality
6. A restriction class with the property owl:maxCardinality
7. A restriction class with the property owl:minCardinality
8. A restriction class with the property owl:qualifiedCardinality
9. A restriction class with the property owl:maxQualifiedCardinality
10. A restriction class with the property owl:minQualifiedCardinality
11. A subclass of some other class (rdfs:subClassOf)
12. An equivalent class of some other class (owl:equivalentClass)
13. A class that is the union of other classes (owl:unionOf)
14. A class that is the intersection of other classes (owl:intersectionOf)
15. A class that consists of the enumeration of individuals (owl:oneOf)
16. A class that is the complement of another class (owl:complementOf)
17. A class that is the collection of all disjoint classes (owl:AllDisjointClasses)
18. A property that is a RDF property (rdf:Property)
19. A property that is an object property (owl:ObjectProperty)
20. A property that is a datatype property (owl:DatatypeProperty)
21. An anonymous inverse property (owl:inverseOf)
22. A datatype (rdfs:Datatype)
23. A datatype that is the union, intersection, enumeration or complement of other datatypes
24. A datatype restriction (owl:onDatatype / owl:withRestrictions)
25. A named individual
26. A concept (skos:Concept)
27. A concept scheme (skos:ConceptScheme)
28. A property between a concept and another concept (any property)
29. A property between a concept and a concept scheme (any property)
30. A node shape in SHACL
31. A property shape in SHACL

### To do:

- rdfs:subPropertyOf and owl:equivalentProperty (the rules exist, but are currently disabled)
- owl:AllDisjointProperties
- owl:FunctionalProperty
- owl:InverseFunctionalProperty
- owl:AnnotationProperty
- owl:Axiom
- SPARQL rule
- SPARQL function
- SHACL Parameter

And testing and solving the many expected issues when processing other ontologies. Work in progress.

### Example

Using the tool in this repository we can transform any ontology, concept scheme, shape or graph into a diagram. Let us take the [Organization ontology](https://www.w3.org/TR/vocab-org/) of W3C as an example. For reasons of brevity and clarity, let's zoom in on some aspects of the model:


```
org:Organization a owl:Class, rdfs:Class;
    rdfs:subClassOf  foaf:Agent;
    owl:equivalentClass foaf:Organization;
    rdfs:label "Organization"@en;
    owl:hasKey (org:identifier).

org:Site a owl:Class, rdfs:Class;
    rdfs:label "Site"@en.

org:OrganizationalCollaboration a owl:Class, rdfs:Class;

    rdfs:subClassOf  org:Organization;
    owl:equivalentClass
         [ a  owl:Class ;
           owl:intersectionOf (
               org:Organization 
               [a  owl:Restriction ;
                   owl:allValuesFrom org:Organization ;
                   owl:onProperty org:hasMember
               ]
           )
         ]; 
    rdfs:label "Endeavour"@en.

org:basedAt a owl:ObjectProperty, rdf:Property;
    rdfs:label "based At"@en;
    rdfs:domain foaf:Person;
    rdfs:range  org:Site.

org:location a owl:DatatypeProperty, rdf:Property;
    rdfs:label "location"@en;
    rdfs:domain foaf:Person;
    rdfs:range  xsd:string.

org:hasMember a owl:ObjectProperty, rdf:Property;
    rdfs:label "has member"@en;
    rdfs:domain org:Organization;
    rdfs:range  foaf:Agent.
```

This translates to the following Mermaid diagram:

```
graph TB
classDef Datatype fill:#9c6,stroke:#9c6;

http://www.w3.org/ns/org#Organization((org:Organization)) -- org:hasMember --> http://xmlns.com/foaf/0.1/Agent((foaf:Agent))
subgraph b1[Restriction ∀ R C]
b1thing((thing)) --> b1http://www.w3.org/ns/org#hasMember[org:hasMember]

                                                                  
                                                                                                                                            
b1http://www.w3.org/ns/org#hasMember[org:hasMember]
 -- only --> b1http://www.w3.org/ns/org#Organization((org:Organization))

end

http://www.w3.org/ns/org#Site((org:Site))
http://www.w3.org/ns/org#Organization((org:Organization)) -- subClassOf --> http://xmlns.com/foaf/0.1/Agent((foaf:Agent))

subgraph b2[Intersection C ∩ D]
b2http://www.w3.org/ns/org#Organization((org:Organization)) -- and --- b1
end

http://xmlns.com/foaf/0.1/Person((foaf:Person)) -- org:location --> http://www.w3.org/2001/XMLSchema#string((xsd:string)):::Datatype
http://xmlns.com/foaf/0.1/Person((foaf:Person)) -- org:basedAt --> http://www.w3.org/ns/org#Site((org:Site))
http://www.w3.org/ns/org#OrganizationalCollaboration((org:OrganizationalCollaboration)) -- equivalentTo --> b2((Anonymous class))

http://www.w3.org/ns/org#OrganizationalCollaboration((org:OrganizationalCollaboration)) -- subClassOf --> http://www.w3.org/ns/org#Organization((org:Organization))

http://www.w3.org/ns/org#Organization((org:Organization)) -- equivalentTo --> http://xmlns.com/foaf/0.1/Organization((foaf:Organization))
```
This Mermaid code is generated by the OntoMermaid Vocabulary as described in this repository. For your comfort, a Python tool was added that outputs an HTML file containing this diagram code and which can be rendered by just opening the file in any browser. Here is the example result:

![An example of a Mermaid diagram of an owl ontology](/examples/ExampleOntology.jpg)


In the examples folder there are more generated HTML files with diagrams of existing W3C ontologies like the [Organization ontology](https://www.w3.org/TR/vocab-org/) and the [Provenance ontology](https://www.w3.org/TR/prov-o/) (download and open in browser):

Diagram of the [Organization ontology](/examples/org-diagram.html)

Diagram of the [Provenance ontology](/examples/prov-diagram.html)

Diagram of the [SHACL ontology](/examples/shacl-diagram.html)

Diagram of the [Friend-of-a-friend ontology](/examples/foaf-diagram.html)

Diagram of the [Dublin Core Terms ontology](/examples/dct-diagram.html)

Diagram of the [SKOS ontology](/examples/skos-diagram.html)


## Installation

OntoMermaid needs Python 3.11 or higher. Run this from the project root:

```bash
pip install -e ".[web]"
```

For command-line use only, `pip install -e .` is enough.

### SHACL engine

OntoMermaid runs on the turbo versions of rdflib and pySHACL (`rdflib-turbo` and `pyshacl-turbo`, currently pre-releases). They are installed automatically and make `import rdflib` and `import pyshacl` load the turbo versions. Blank nodes are replaced by IRIs before the rules run, so that both engines give the same diagrams.

To use classic pySHACL instead, install it next to the turbo packages and switch the turbo alias off:

```bash
pip install -e ".[classic]"
TURBO_ALIAS=0 ontomermaid
```

In PowerShell, use `$env:TURBO_ALIAS = "0"` and remove it again with `Remove-Item Env:TURBO_ALIAS` in case you want to switch back to the turbo variant.

## Web playground

![An example of the OntoMermaid playground](/examples/ExamplePlayground.jpg)

```bash
ontomermaid-playground
```
Starts the playground at http://127.0.0.1:5000. Stop it with Ctrl+C.

```bash
flask --app ontomermaid.web run --port 8000
```
Starts the playground on another port.

With the **Components** checkboxes you choose what is shown, for example which SKOS relation types appear in a concept diagram. The command line always shows all components.

### Labels and languages

The arrows of a concept diagram are labelled with the relation's label in the chosen language. These labels are in `src/ontomermaid/specification/skos-labels.trig`, in English and in Dutch (the terms of [NL-SBB](https://github.com/Geonovum/NL-SBB/blob/main/concepts/thesaurus.ttl)). A relation without a label in the chosen language is shown with its local name, for example `broader`. To add a language, add its labels to that file.

## Bulk processing

The `ontomermaid` command processes `.ttl` and `.trig` files. Give it files, folders or glob patterns;
folders are not searched recursively. For each file it writes an HTML diagram and a TriG file.

```bash
ontomermaid
```
Processes the files in the current folder and writes the results to `./output`.

```bash
ontomermaid my-ontologies -o diagrams
```
Reads from `my-ontologies` and writes to `diagrams`.

```bash
ontomermaid my-ontology.ttl
```
Processes a single `.ttl` or `.trig` file.

```bash
ontomermaid first.ttl second.trig -o diagrams
```
Processes several files in one run.

```bash
ontomermaid "ontologies/*.ttl"
```
Processes all files that match a glob pattern.

```bash
ontomermaid --type shape
```
Visualizes SHACL shapes. Other types are `ontology` (default), `concept` and `graph`.

```bash
ontomermaid --type graph --graph https://example.org/my-graph
```
Visualizes the named graph with the given IRI.

```bash
ontomermaid --notation "prefixed IRI"
```
Sets how resources are named: `label` (default), `"prefixed IRI"` or `"full IRI"`.

```bash
ontomermaid --language nl
```
Uses Dutch labels where available (for SKOS relations: the terms of NL-SBB). The default is English.

```bash
ontomermaid --namespace https://example.org/id/
```
Sets the namespace for resources created during generation.

```bash
ontomermaid --help
```
Shows all options.

## License

The code is licensed under the [MIT License](LICENSE). The documentation and the vocabularies are licensed under [CC BY 4.0](LICENSE-CC-BY-4.0).
