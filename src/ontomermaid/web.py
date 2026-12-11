"""OntoMermaid playground"""
import tempfile
from pathlib import Path

from flask import Flask, render_template, request, send_from_directory, url_for

from .components import COMPONENTS
from .generator import generate

app = Flask(__name__)

OUTPUT = Path(tempfile.mkdtemp(prefix="ontomermaid-"))


@app.route('/static/<any("diagram.html", "diagram.trig", "ontology.trig"):name>')
def output(name):
    return send_from_directory(OUTPUT, name, max_age=0)


def page(**values):
    return render_template("index.html", components=COMPONENTS, form=request.form, **values)


@app.route("/")
def index():
    return page(status="Ready")


@app.route("/runOntoMermaid", methods=["POST"])
def run():
    form = request.form
    (OUTPUT / "ontology.trig").write_text(form["ontology"], encoding="utf-8")
    try:
        html, data = generate(
            form["ontology"],
            document_namespace=form["documentNamespace"],

            graph=form.get("graph") or "https://example.org/mermaid/graph",
            visualized_object=form.get("visualizedObject"),
            notation_type=form.get("notationType"),
            language=form.get("language"),
            include=form.getlist("include"),
        )
    except Exception as error:
        app.logger.exception("Generation failed")
        return page(status=f"Error: {error}")

    (OUTPUT / "diagram.html").write_text(html, encoding="utf-8")
    data.serialize(destination=OUTPUT / "diagram.trig", format="trig")
    source = url_for("static", filename="diagram.html")
    return page(status="Ready",
                htmlOutput=f'<iframe src="{source}" class="diagram-frame"></iframe>')


def main():
    app.run()
