from flask import Flask, request, render_template, url_for
from rdflib import Namespace, Literal, RDF, URIRef, Dataset, BNode
from pyshacl import shacl_rules
import datetime
import os
import logging

# html5rdf triggers unnecessary warnings
logging.getLogger("html5rdf").setLevel(logging.CRITICAL)
logging.getLogger("rdflib").setLevel(logging.CRITICAL)

try:
    # Command prompt execution: current directory is based on location of playground.py file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    directory_path = os.path.abspath(os.path.join(current_dir, '..', '..'))
    template_folder = 'templates' 
    static_folder   = 'static' 

except NameError:
    # Python IDE exectution: current directory is based on the IDE working directory in Spyder, Jupyter or iPython.
    # PLEASE NOTE: Set working directory in IDE to OntoMermaid root dir.
    current_dir = os.getcwd()
    directory_path  = os.path.abspath(os.path.join(current_dir))
    template_folder = 'tools/playground/templates' 
    static_folder   = 'tools/playground/static' 

app = Flask(__name__, template_folder=template_folder, static_folder=static_folder)

# namespace declaration
rdf      = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
rdfs     = Namespace("http://www.w3.org/2000/01/rdf-schema#")
dct      = Namespace("http://purl.org/dc/terms/")
mermaid  = Namespace('https://mermaid.org/ontomermaid/model/def/')

# Function to read a graph (as a string) from a file 
def readStringFromFile(file_path):
    # Open each file in read mode
    with open(file_path, 'r', encoding='utf-8') as file:
            # Read the content of the file and append it to the existing string
            file_content = file.read()
    return file_content

# Function to write a graph to a file
def writeGraph(graph, name):
    graph.serialize(destination=directory_path + "/tools/playground/static/" + name + ".trig", format="trig")

def createGraphIdentifier(graph):
    if graph.startswith("_:"):
        raise ValueError(
            "Blank nodes are not supported as graph identifiers. "
            "Please provide a valid IRI."
        )

    graph_identifier = URIRef(graph)

    return graph_identifier
    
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
  
mermaid_status_query  = readStringFromFile(directory_path + "/tools/playground/static/mermaidStatusQuery.rq")
mermaid_result_query  = readStringFromFile(directory_path + "/tools/playground/static/mermaidResultQuery.rq")
ontology_query        = readStringFromFile(directory_path + "/tools/playground/static/ontologyQuery.rq")
dom_vocabulary        = readStringFromFile(directory_path + "/specification/dom - core.trig")
html_vocabulary       = readStringFromFile(directory_path + "/specification/html - core.trig")
html_status_query     = readStringFromFile(directory_path + "/tools/playground/static/htmlStatusQuery.rq")
html_result_query     = readStringFromFile(directory_path + "/tools/playground/static/htmlResultQuery.rq")

def generateDiagram(mermaid_generator, serializable_graph):
        
        print ("...executing SHACL - Mermaid-diagram")
        # call PyShacl engine and apply the Mermaid vocabulary to the ontology to be visualized
        shacl_rules(
        data_graph=serializable_graph,
        shacl_graph=mermaid_generator,
        data_graph_format="trig",
        shacl_graph_format="trig",
        advanced=True,
        inplace=True,
        inference=None,
        iterate_rules=False, #rather than setting this to true, it is better to do the iteration in the script as PyShacl seems to have some buggy behavior around iteration.
        debug=False,
        )
        
        statusquery = serializable_graph.query(mermaid_status_query)       
        writeGraph(serializable_graph, 'diagram')
        # Check whether another iteration is needed. If every OWL and RDFS construct contains a mermaid:syntax statement, the processing is considered done.
        for status in statusquery:
            if status == False:
                return generateDiagram(mermaid_generator, serializable_graph)
            else:        
                serializable_graph.parse(data=html_vocabulary, format="trig")
                serializable_graph.parse(data=dom_vocabulary, format="trig")
                mermaidFragment = generateHTML(html_vocabulary, serializable_graph)
                output_file_path = directory_path+"/tools/playground/static/diagram.html"
                    
                    # Write the HTML content to the output file
                with open(output_file_path, "w", encoding="utf-8") as file:
                     file.write(mermaidFragment) 
                return serializable_graph                     

def generateHTML(shaclgraph, serializable_graph):
        
        print ("...executing SHACL - HTML-document")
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
                return generateHTML(shaclgraph, serializable_graph)
         
            else:
                htmlQuery = serializable_graph.query(html_result_query)
                for html in htmlQuery:
                    return html.fragment
                
@app.route('/runOntoMermaid', methods=['POST'])
def runOntoMermaid():
    print("Starting generation of the Mermaid diagram...")
    
    #1 Retrieve content from user
    ontology = request.form['ontology']
    documentNamespace = request.form['documentNamespace']
    visualizedObject = request.form.get('visualizedObject')
    graph = request.form.get('graph')
    notationType = request.form.get('notationType')
    language = request.form.get('language')
    
    #2 Retrieve which components of the ontology need to be specified in the document
    conceptSchemes = request.form.get('conceptSchemes') == 'true'
    concepts = request.form.get('concepts') == 'true'
    classes = request.form.get('classes') == 'true'
    objectProperties = request.form.get('objectProperties') == 'true'
    datatypeProperties = request.form.get('datatypeProperties') == 'true'
    rdfProperties = request.form.get('rdfProperties') == 'true'
    subProperties = request.form.get('subProperties') == 'true'
    equivalentProperties = request.form.get('equivalentProperties') == 'true'
    datatypes = request.form.get('datatypes') == 'true'    
    nodeshapes = request.form.get('nodeshapes') == 'true'
    namedIndividuals = request.form.get('namedIndividuals') == 'true'
    
    # Validate graph identifier
    try:
        graph_identifier = createGraphIdentifier(graph)
    
    except ValueError as e:
        return render_template(
            'index.html',
            ontology=ontology,
            conceptSchemes=conceptSchemes,
            concepts=concepts,
            classes=classes,
            objectProperties=objectProperties,
            datatypeProperties=datatypeProperties,
            rdfProperties=rdfProperties,
            nodeshapes=nodeshapes,
            namedIndividuals=namedIndividuals,
            subProperties=subProperties,
            equivalentProperties=equivalentProperties,
            datatypes=datatypes,
            status=f'Error: {e}'
        )
    
    # Write ontology to file
    ontology_filepath = directory_path + "/tools/playground/static/ontology.trig"  
    with open(ontology_filepath, 'w', encoding='utf-8') as file:
       file.write(str(ontology))

    # Initialize graph
    generation_iri = hash(ontology + str(datetime.datetime.now()))
    generationGraph = Dataset(default_union=True)
    doc = Namespace(documentNamespace)    
    generationGraph.bind("mermaid", mermaid)    
    generationGraph.bind("doc", doc)    
    
    # Add triples to be able to kickstart the SHACL engine later.
    
    #1 Add content from user
    generationGraph.add((doc[generation_iri], RDF.type, mermaid.Generation))
    generationGraph.add((doc[generation_iri], mermaid.documentNamespace, Literal(documentNamespace)))  
    generationGraph.add((doc[generation_iri], mermaid.graph, graph_identifier))
    generationGraph.add((doc[generation_iri], mermaid.notationType, Literal(notationType)))      
    generationGraph.add((doc[generation_iri], mermaid.language, Literal(language)))      
    generationGraph.add((doc[generation_iri], mermaid.object, Literal(visualizedObject)))        
      
    #2 Establish which components of the ontology need to be specified in the document
    if conceptSchemes:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("conceptscheme")))
    
    if concepts:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("concept")))
    
    if classes:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("class")))
    
    if objectProperties:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("object property")))
    
    if datatypeProperties:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("datatype property")))
    
    if rdfProperties:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("rdf property")))
        
    if subProperties:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("subproperty")))

    if equivalentProperties:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("equivalent property")))        
    
    if datatypes:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("datatype")))
        
    if nodeshapes:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("nodeshape")))
    
    if namedIndividuals:
        generationGraph.add((doc[generation_iri], mermaid.include, Literal("named individual")))


    mermaid_vocabulary = mermaid_vocabularies.get(visualizedObject)
    # Let us establish which ontology needs to be documented in ReSpec
    print("Parsing the mermaid vocabulary...")
    try:
       generationGraph.parse(data=mermaid_vocabulary , format="trig")
    
    except Exception as e:
        error_message = str(e)
        return render_template('index.html', 
                               ontology=ontology, 
                               conceptSchemes = conceptSchemes,
                               concepts = concepts,
                               classes = classes,
                               objectProperties = objectProperties,
                               datatypeProperties = datatypeProperties,
                               rdfProperties = rdfProperties,
                               nodeshapes = nodeshapes,
                               namedIndividuals = namedIndividuals,
                               status='Error: Unable to parse Mermaid - {}'.format(error_message))
    
    print("Parsing the ontology...")
    try:
       generationGraph.parse(data=ontology , format="trig")
       
    except Exception as e:
        error_message = str(e)
        return render_template('index.html', 
                               ontology=ontology, 
                               conceptSchemes = conceptSchemes,
                               concepts = concepts,
                               classes = classes,
                               objectProperties = objectProperties,
                               datatypeProperties = datatypeProperties,
                               rdfProperties = rdfProperties,
                               nodeshapes = nodeshapes,
                               namedIndividuals = namedIndividuals,
                               status='Error: Unable to parse the ontology - {}'.format(error_message))

    # Establishing ontology to be visualised
    ontologyQuery = generationGraph.query(ontology_query) 
    for result in ontologyQuery:
        generationGraph.add((doc[generation_iri], dct.subject, URIRef(result.ontology)))
        
    # Generating Mermaid diagram 
    generateDiagram(mermaid_vocabulary, generationGraph)
    writeGraph(generationGraph, 'diagram')
    
    src_filepath = url_for('static', filename='diagram.html')
    
    print("...Done")
    
    return render_template('index.html', htmlOutput='<iframe src='+ src_filepath + ' class="diagram-frame"></iframe>',
                           ontology=ontology, 
                           conceptSchemes = conceptSchemes,
                           concepts = concepts,
                           classes = classes,
                           objectProperties = objectProperties,
                           datatypeProperties = datatypeProperties,
                           rdfProperties = rdfProperties,
                           nodeshapes = nodeshapes,
                           namedIndividuals = namedIndividuals,
                           subProperties = subProperties,
                           equivalentProperties = equivalentProperties,
                           datatypes = datatypes, 
                           status ='Ready'
                           )

@app.route('/')
def index():
    return render_template('index.html', 
                           ontology='Place your ontology in turtle code here', 
                           conceptSchemes=True,
                           concepts=True,
                           classes=True,
                           objectProperties=True,
                           datatypeProperties=True,
                           rdfProperties=True,
                           nodeshapes=True,
                           namedIndividuals=True,
                           subProperties = True,
                           equivalentProperties = True,
                           datatypes = True, 
                           status='Ready'
                           )

if __name__ == '__main__':
    app.run()
