
import tempfile
from pathlib import Path

from flask import Flask, render_template, request, send_from_directory, url_for

from .generator import generate

COMPONENTS = {
    "conceptSchemes": "conceptscheme",
    "concepts": "concept",
    "classes": "class",
    "objectProperties": "object property",
    "datatypeProperties": "datatype property",
    "rdfProperties": "rdf property",
    "subProperties": "subproperty",
    "equivalentProperties": "equivalent property",
    "datatypes": "datatype",
    "nodeshapes": "nodeshape",
    "namedIndividuals": "named individual",
}

app = Flask(__name__)

OUTPUT = Path(tempfile.mkdtemp(prefix="ontomermaid-"))


@app.route('/static/<any("diagram.html", "diagram.trig", "ontology.trig"):name>')
def output(name):
    return send_from_directory(OUTPUT, name, max_age=0)


@app.route("/")
def index():
    return render_template("index.html", ontology="Place your ontology in turtle code here",
                           status="Ready", **dict.fromkeys(COMPONENTS, True))


@app.route("/runOntoMermaid", methods=["POST"])
def run():
    form = request.form
    ontology = form["ontology"]
    page = {key: form.get(key) == "true" for key in COMPONENTS}
    page["ontology"] = ontology
    (OUTPUT / "ontology.trig").write_text(ontology, encoding="utf-8")
    try:
        html, data = generate(
            ontology,
            document_namespace=form["documentNamespace"],
            graph=form.get("graph", ""),
            visualized_object=form.get("visualizedObject"),
            notation_type=form.get("notationType"),
            language=form.get("language"),
            include=[value for key, value in COMPONENTS.items() if page[key]],
        )
    except Exception as error:
        app.logger.exception("Generation failed")
        return render_template("index.html", status=f"Error: {error}", **page)

    (OUTPUT / "diagram.html").write_text(html, encoding="utf-8")
    data.serialize(destination=OUTPUT / "diagram.trig", format="trig")
    source = url_for("static", filename="diagram.html")
    return render_template("index.html", status="Ready", **page,
                           htmlOutput=f'<iframe src="{source}" class="diagram-frame"></iframe>')


def main():
    app.run()
