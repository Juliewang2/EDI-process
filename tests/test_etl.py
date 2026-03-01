# tests/test_etl.py
from app.etl.pipeline import process_file
from app.parser.xml_parser import parse_xml

def test_pipeline():
    count = process_file("data/shipment.xml")
    assert count > 0