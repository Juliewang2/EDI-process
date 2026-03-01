# app/api.py
from flask import Flask, request, jsonify
from app.etl.pipeline import process_file
from app.parser.xml_parser import parse_xml
from app.transform.transformer import transform
from app.db.database import insert_data
app = Flask(__name__)

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    path = f"data/{file.filename}"
    file.save(path)

    result = process_file(path)
    return jsonify({"status": "processed", "records": result})

if __name__ == "__main__":
    app.run(debug=True)