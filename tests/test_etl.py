# tests/test_etl.py
from etl.pipeline import process_file

def test_pipeline():
    count = process_file("data/shipment.xml")
    assert count > 0