from app.parser.xml_parser import parse_xml


def test_parse_xml_returns_list():
    data = parse_xml("data/shipment.xml")
    assert isinstance(data, list)


def test_parse_xml_not_empty():
    data = parse_xml("data/shipment.xml")
    assert len(data) > 0


def test_parse_xml_fields_exist():
    data = parse_xml("data/shipment.xml")
    first = data[0]
    assert "order_id" in first
    assert "client" in first
    assert "city" in first
    assert "weight" in first