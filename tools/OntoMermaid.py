# -*- coding: utf-8 -*-
"""
Created on Wed Jul  5 18:40:53 2023

@author: Flores Bakker

The Mermaid Vocabulary.

With the script OntoMermaid.py one can transform OWL into Mermaid diagrams.

Usage: 

1. Place an arbitrary ontology (as trig file *.trig or turtle file *.ttl) in the input folder.
2. In the command prompt, run 'python OntoMermaid.py'
3. Go to the output folder and grab your enriched trig file, now including Mermaid labels. You can also grab the resulting HTML file.

"""
import os
from rdflib import Namespace, Dataset, RDF, Literal
from pyshacl import shacl_rules
import datetime
import contextlib
import logging

# html5rdf triggers unnecessary warnings
logging.getLogger("html5rdf").setLevel(logging.CRITICAL)
logging.getLogger("rdflib").setLevel(logging.CRITICAL)

try:
    # Command prompt execution: current directory is based on location of OntoMermaid.py file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    directory_path = os.path.abspath(os.path.join(current_dir, '..'))

except NameError:
    # Python IDE exectution: current directory is based on the IDE working directory in Spyder, Jupyter or iPython.
    # PLEASE NOTE: Set working directory in IDE to OntoMermaid root dir.
    current_dir = os.getcwd()
    directory_path  = os.path.abspath(os.path.join(current_dir))

# namespace declaration
rdf      = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
rdfs     = Namespace("http://www.w3.org/2000/01/rdf-schema#")
dct      = Namespace("http://purl.org/dc/terms/")
html     = Namespace("https://www.w3.org/html/model/def/")
mermaid  = Namespace('https://mermaid.org/ontomermaid/model/def/')

# Function to read a graph (as a string) from a file 
def readStringFromFile(file_path):
    # Open each file in read mode
    with open(file_path, 'r', encoding='utf-8') as file:
            # Read the content of the file and append it to the existing string
            file_content = file.read()
    return file_content

# Get the vocabularies and place it in a string
mermaid_ontology      = readStringFromFile(directory_path + "/specification/mermaidOntology.trig")
mermaid_graph         = readStringFromFile(directory_path + "/specification/mermaidGraph.trig")
mermaid_concept       = readStringFromFile(directory_path + "/specification/mermaidConcept.trig")
mermaid_shape         = readStringFromFile(directory_path + "/specification/mermaidShape.trig")

mermaid_vocabularies = {
    'ontology':   mermaid_ontology,
    'graph'   :   mermaid_graph,
    'concept' :   mermaid_concept,
    'shape'   :   mermaid_shape    
    }

mermaid_vocabulary    = mermaid_ontology
mermaid_status_query  = readStringFromFile(directory_path + "/tools/playground/static/mermaidStatusQuery.rq")
mermaid_result_query  = readStringFromFile(directory_path + "/tools/playground/static/mermaidResultQuery.rq")
ontology_query        = readStringFromFile(directory_path + "/tools/playground/static/ontologyQuery.rq")
dom_vocabulary        = readStringFromFile(directory_path + "/specification/dom - core.trig")
html_vocabulary       = readStringFromFile(directory_path + "/specification/html - core.trig")
html_status_query     = readStringFromFile(directory_path + "/tools/playground/static/htmlStatusQuery.rq")
html_result_query     = readStringFromFile(directory_path + "/tools/playground/static/htmlResultQuery.rq")

documentNamespace = "https://example.org/mermaid/id/"
documentLanguage = 'en' # or 'nl'
notationType = "prefixed IRI" #  Choose from "full IRI", "prefixed IRI" or "label" .
# graph = "https://example.org/mermaid/graph/" # When you want to visualize a graph, then add the graph IRI.
doc = Namespace(documentNamespace)

# Function to write a graph to a file
def writeGraph(graph, name):
    graph.serialize(destination=directory_path + "/tools/output/" + name + ".trig", format="trig")

# Function that calls the PyShacl engine and applies the Mermaid vocabulary so that the ontology can be visualized
def generateMermaid(mermaid_generator, serializable_graph):
            
        shacl_rules(
         data_graph=serializable_graph, 
         shacl_graph=mermaid_generator,  
         data_graph_format="trig",
         shacl_graph_format="trig",
         advanced=True,
         inplace=True,
         inference=None)
              
        statusquery = serializable_graph.query(mermaid_status_query)

        # Check whether another iteration is needed. 
        for status in statusquery:
            if status == False:
                writeGraph(serializable_graph, filename_stem + "-mermaid")
                return generateMermaid(mermaid_generator, serializable_graph)
            else: 
                 print ('...succesfully generated RDF-triples representing a Mermaid-diagram.')
                 writeGraph(serializable_graph, filename_stem + "-mermaid")  
                 return serializable_graph

def generateHTML(shaclgraph, serializable_graph):
        
        # call PyShacl engine and apply the html vocabulary to the serializable html document
        shacl_rules(
        data_graph=serializable_graph,
        shacl_graph=shaclgraph,
        data_graph_format="trig",
        shacl_graph_format="trig",
        advanced=True,
        inplace=True,
        inference=None
        )
      
        # Query to know if the document has been fully serialised by testing whether the root has a html:fragment property. If it has, the algorithm has reached the final level of the document.
        statusQuery = serializable_graph.query(html_status_query) 

        # Check whether another iteration is needed. If the html root of the document contains a html:fragment statement then the serialisation is considered done.
        for status in statusQuery:
            if status == False:
                writeGraph(serializable_graph, filename_stem + '-html')
                return generateHTML(shaclgraph, serializable_graph)
         
            else:
                writeGraph(serializable_graph, filename_stem + '-html')
                htmlQuery = serializable_graph.query(html_result_query)
                for html in htmlQuery:
                    print ('...succesfully generated RDF-triples representing a HTML-document with a Mermaid-diagram.')
                    return html.fragment

                 
# loop through any turtle files in the input directory
for filename in os.listdir(directory_path+"/tools/input"):
    if filename.endswith(".trig" or ".ttl" ):
        file_path = os.path.join(directory_path+"/tools/input", filename)

        serializable_graph = Dataset(default_union=True)
        diagram_graph = Dataset(default_union=True)
        
        
        # Establish the stem of the file name for reuse in newly created files
        filename_stem = os.path.splitext(filename)[0]
                
        # Get some ontology to be transformed from OWL to Manchester Syntax. The ontology needs to be placed in the input directory.
        ontology_graph = readStringFromFile(file_path)   

        # Join the manchester syntax and the ontology to be transformed into one big string.
        serializable_graph_string = ontology_graph +'\n\n' + mermaid_vocabulary
        
        # Create a graph of the string consisting of the mermaid syntax, the ontology to be visualized and some metadata that guides the process.

        serializable_graph.parse(data=serializable_graph_string , format="trig")
        serializable_graph.bind("mermaid", mermaid)
        serializable_graph.bind("doc", doc)          
        generation_iri = str(hash(str(datetime.datetime.now())))      
        serializable_graph.add((doc[generation_iri], RDF.type, mermaid.Generation))
        serializable_graph.add((doc[generation_iri], mermaid.language, Literal(documentLanguage)))        
        serializable_graph.add((doc[generation_iri], mermaid.documentNamespace, Literal(documentNamespace))) 
        serializable_graph.add((doc[generation_iri], mermaid.notationType, Literal(notationType)))      
#       serializable_graph.add((doc[generation_iri], mermaid.graph, URIRef(graph)))  
        # Establish which components of the ontology need to be specified in the document
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("conceptscheme")))
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("concept")))
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("class")))
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("object property")))
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("datatype property")))
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("rdf property")))
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("subproperty")))
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("equivalent property")))        
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("datatype")))
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("nodeshape")))
        serializable_graph.add((doc[generation_iri], mermaid.include, Literal("named individual")))
        
        # Inform user
        print ('\nStarting to generate a Mermaid-diagram for the ontology as contained in file ',filename, '...')
        
        # Call the shacl engine with the Mermaid vocabulary and the ontology to be visualized
        diagram_graph = generateMermaid(mermaid_vocabulary, serializable_graph)   
        diagram_graph.parse(data=html_vocabulary, format="trig")
        diagram_graph.parse(data=dom_vocabulary, format="trig")
        
        with open(os.devnull, 'w') as devnull:
             with contextlib.redirect_stderr(devnull):        
                  html_fragment = generateHTML(html_vocabulary, diagram_graph)
        filepath = directory_path+"/tools/output/" + filename_stem + "-diagram.html"
        with open(filepath, 'w', encoding='utf-8') as file:
           file.write(html_fragment)
        # Inform user
        print ('...succesfully generated a HTML-document containing a Mermaid-diagram based on the previously generated RDF-triples...')
        print ('Done.')        
