import xml.etree.ElementTree as ET

def parse_xml(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()

    shipments = []
    for s in root.findall("Shipment"):
        shipments.append({
            "order_id": s.find("OrderID").text,
            "client": s.find("Client").text,
            "city": s.find("City").text,
            "weight": float(s.find("Weight").text)
        })
    return shipments