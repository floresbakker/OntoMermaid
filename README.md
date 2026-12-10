# About

A family of RDF-based vocabularies to express OWL ontologies, SKOS concepts, SHACL shapes and graphs of RDF triples into Mermaid diagram language. Simply input your OWL ontology, SKOS concepts, SHACL shapes and graphs and let the SHACL-based OntoMermaid generate a HTML document with a visual depiction of your input.


## Ontology

![An example of a Mermaid diagram of an owl ontology](/examples/ExampleOntology.jpg)

## Concept

![An example of a Mermaid diagram of a RDF-based graph](/examples/ExampleConcept.jpg)

## Graph

![An example of a Mermaid diagram of a RDF-based graph](/examples/ExampleGraph.jpg)

## Shape

![An example of a Mermaid diagram of an owl ontology](/examples/ExampleShape.jpg)

## Status

Unstable, no release yet. Permanent beta. Work in progress.

## Abstract

The RDF-based vocabularies of OntoMermaid can express OWL ontologies, SKOS concepts, SHACL shapes and graphs of RDF triples into the visual language of Mermaid diagram language. Simply input your OWL ontology, SKOS concepts and graphs and let the SHACL-based OntoMermaid generate a HTML document with a visual depiction of your input.

OntoMermaid is able to show complex logical structures in OWL, SKOS, SHACL and RDF-based graphs, making them more accessible to a wider audience. It does so through a number of RDF-based vocabularies, which contain both OWL classes and properties as well as SHACL rules. The idea is that software, with its code, logic, GUI and the like, is just as well data that can be expressed in an interoperable and semantic way. No vendor lock-in and no expert lock-in for some random programming language, just RDF and SPARQL. Maintenance and further development of the software become less cumbersome and more joyful.

![overview](/Overview.jpg)

## Introduction
Ontologies play a vital role in knowledge representation and reasoning within various domains. OWL, a standard ontology language, offers a powerful and expressive framework for defining ontological structures. SKOS offers a vocabulary to model concept schemes and concepts. SHACL offers both validation models as well as execution models. Data can reside in complex graphs. However, the complexity of these ontologies can be a barrier to comprehension for many stakeholders, especially those without a deep understanding of formal logic or ontology engineering. This challenge has inspired the development of an RDF-based vocabulary that translates these ontologies into Mermaid diagrams, known for their intuitive and visually appealing representation of complex relationships. In this readme, we introduce this innovative approach and discuss its potential to bridge the gap between ontology experts and non-experts, making ontological knowledge more accessible and comprehensible.

## Background
The development of ontologies has grown in significance across diverse fields, from bioinformatics to the semantic web, due to their capacity to model and organize complex knowledge structures. OWL, as a semantic web standard, offers a robust framework for defining ontological concepts, relationships, and axioms. On the other hand, Mermaid is a versatile diagramming language renowned for its capacity to create visually engaging and easily interpretable diagrams. The fusion of these two paradigms aims to harness the formal power of OWL for ontology engineering while making it more user-friendly through visualization in Mermaid diagrams. This innovation stands at the intersection of knowledge representation, ontology engineering, and visual communication, promising to enhance the efficiency and accessibility of ontology development and application.

## Objective
The primary objective of the RDF-based OntoMermaid vocabulary is to facilitate the translation of OWL ontologies, SKOS concepts, SHACL shapes and RDF-based graphs into Mermaid diagrams, resulting in a visually comprehensible representation of complex knowledge structures. By doing so, it aims to address the challenge of making ontological knowledge accessible to a broader audience, including domain experts, decision-makers, and non-experts. Furthermore, this vocabulary seeks to enhance the semantic richness of Mermaid diagrams by embedding RDF metadata, thus enabling semantic annotation and enabling the integration of ontological knowledge with the broader Semantic Web ecosystem. This research endeavors to promote efficient ontology representation, fostering knowledge sharing, and supporting various applications where ontologies play a crucial role.

## Audience
This work is intended for a diverse audience, encompassing ontology engineers, domain experts, data scientists, knowledge managers, and anyone interested in knowledge representation and visualization. Ontology engineers will find in this vocabulary a novel tool for translating complex ontological structures into visually intuitive diagrams. Domain experts and decision-makers will benefit from the enhanced accessibility and clarity of knowledge representations, aiding in informed decision-making. Data scientists and knowledge managers can use this approach to bridge the gap between domain-specific ontologies and data visualization, improving data integration and interpretation. In summary, this research addresses a wide range of stakeholders and contributes to the democratization of ontology usage and understanding across different fields.

## Ontology of OntoMermaid

The ontology of OntoMermaid consists of rules to visualize ontology components, expressed in SHACL NodeShapes . 

It has NodeShapes for the following ontology components:

1. An atomic class (owl:Class or rdfs:Class);
2. A restriction class with the property owl:allValuesFrom
3. A restriction class with the property owl:someValuesFrom
4. A restriction class with the property owl:hasValue
5. A restriction class with the property owl:cardinality
6. A restriction class with the property owl:maxCardinality
7. A restriction class with the property owl:cardinality
8. A restriction class with the property owl:minCardinality
9. A subclass of some other class (rdfs:SubClassOf)
10. An equivalent class of some other class (owl:equivalentClass)
11. A class that is the union of other classes (owl:unionOf)
12. A class that is the intersection of other classes (owl:intersectionOf)
13. A class that consists of the enumeration of individuals (owl:oneOf)
14. A class that is the complement of another class (owl:complementOf)
15. A class that is the collection of all disjoint classes (owl:AllDisjointClasses)
16. A property that is a RDF property (rdf:Property)
17. A property that is an object property (owl:ObjectProperty)
18. A property that is a datatype property (owl:DatatypeProperty)
19. A property that is a subPropertyOf another property (rdfs:subPropertyOf)
20. A property that is an equivalentProperty to another property (owl:equivalentProperty)
21. A datatype (rdfs:Datatype)
22. A concept (skos:Concept)
23. A concept scheme (skos:ConceptScheme)
24. A property between a concept and another concept (any property)
25. A property between a concept and a concept scheme (any property)
26. A node shape in SHACL
27. A property shape in SHACL

### To do:

22. A complex datatype restriction (owl:onDatatype / owl:withRestrictions)
23. owl:AllDisjointProperties
24. owl:FunctionalProperty
25. owl:InverseFunctionalProperty
26. AnnotationProperty
27. owl:Axiom
28. SPARQL rule
29. SPARQL function

And testing and solving the many expected issues when processing other ontologies. Work in progress.

### Example

Using the tool in this repository we can transform any ontology into a diagram. Let us take the [Organization ontology](https://www.w3.org/TR/vocab-org/) of W3C as an example. For reasons of brevity and clarity, let's zoom in on some aspects of the model:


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

http://www.w3.org/ns/org#Site((org:Site))
http://www.w3.org/ns/org#OrganizationalCollaboration((org:OrganizationalCollaboration)) -- subClassOf --> http://www.w3.org/ns/org#Organization((org:Organization))
http://www.w3.org/ns/org#OrganizationalCollaboration((org:OrganizationalCollaboration)) -- equivalentTo --> nf5ac6820d1194bff983c543b264ea91cb20((Anonymous class))

subgraph nf5ac6820d1194bff983c543b264ea91cb21[Restriction ∀ R C]
nf5ac6820d1194bff983c543b264ea91cb21thing((thing)) --> nf5ac6820d1194bff983c543b264ea91cb21http://www.w3.org/ns/org#hasMember[org:hasMember]
nf5ac6820d1194bff983c543b264ea91cb21http://www.w3.org/ns/org#hasMember[org:hasMember]
 -- only --> nf5ac6820d1194bff983c543b264ea91cb21http://www.w3.org/ns/org#Organization((org:Organization))
end

subgraph nf5ac6820d1194bff983c543b264ea91cb20[Intersection C ∩ D]
nf5ac6820d1194bff983c543b264ea91cb20http://www.w3.org/ns/org#Organization((org:Organization)) -- and --- nf5ac6820d1194bff983c543b264ea91cb21
end

foaf:Person -- org:location --> xsd:string:::Datatype
foaf:Person -- org:basedAt --> http://www.w3.org/ns/org#Site
http://www.w3.org/ns/org#Site -- org:siteOf --> http://www.w3.org/ns/org#Organization

```
This Mermaid code is generated by the tool OntoMermaid.py using the OntoMermaid Vocabulary as described in this repository. For your comfort, the tool outputs an HTML file that contains this diagram code and which can be rendered by just opening the file in any browser. Here is the example result:

![An example of a Mermaid diagram of an owl ontology](/examples/ExampleMermaid.JPG)


In the examples folder there are more generated HTML files with diagrams of existing W3C ontologies like the [Organization ontology](https://www.w3.org/TR/vocab-org/) and the [Provenance ontology](https://www.w3.org/TR/prov-o/) (download and open in browser):

Diagram of the [Organization ontology](/examples/org-diagram.html)

Diagram of the [Provenance ontology](/examples/prov-diagram.html)

Diagram of the [SHACL ontology](/examples/shacl-diagram.html)

Diagram of the [Friend-of-a-friend ontology](/examples/foaf-diagram.html)

Diagram of the [Dublin Core Terms ontology](/examples/dct-diagram.html)

Diagram of the [SKOS ontology](/examples/skos-diagram.html)


# Tools and dependencies

This repository comes with two, fairly primitive, Python-based tools to transform OWL into Mermaid.

1. Playground.py
2. OntoMermaid.py


## Playground.py

![An example of the OntoMermaid playground](/examples/Playground.JPG)

The tool aims to be a visual environment in which you can generate a Mermaid image based on your ontology. The image is available both as a HTML file and as RDF-triples in a TRIG-file.

A. Install all necessary libraries (in this order):

    1. pip install os
    2. pip install pyshacl
    3. pip install rdflib
    4. pip install flask
    5. pip install datetime
    
B. Run the script in the command prompt by typing: 

```
python playground.py
```

C. Go to localhost:5000 in your browser. 

D. You are now ready to use the application. You can choose to process OWL ontologies, SKOS concepts, SHACL shapes or RDF-based graphs.


## OntoMermaid.py

The tool OntoMermaid.py is used to read OWL ontologies and express them in the Mermaid diagram language. If you want to process SKOS concepts, SHACL shapes or RDF-based graphs, then you have to modify the script and pass the right parameter (see inline comments in script).

### How to use OntoMermaid.py

A. Install all necessary libraries:

	1. pip install os
	1. pip install pyshacl
	2. pip install rdflib

B. Place one or more OWL-ontologies (as *.trig files) in the input folder in \mermaid\Tools\Input.

If you want to process SKOS concepts, SHACL shapes or RDF-based graphs you can place them here as well as a *.TRIG file but make sure to modify the script by setting the correct parameter. 

C. Run the script in the command prompt by typing: 

```
python OntoMermaid.py
```

D. Go to the output folder in \mermaid\Tools\Output and grab your generated HTML (*.html) and Trig-file(s) (*.trig). 

