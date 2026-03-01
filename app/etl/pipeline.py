from concurrent.futures import ThreadPoolExecutor

from app.parser.xml_parser import parse_xml
from app.transform.transformer import transform
from app.db.database import insert_data


def process_file(path):
    data = parse_xml(path)

    with ThreadPoolExecutor(max_workers=4) as executor:
        transformed = list(executor.map(transform, data))

    insert_data(transformed)
    return len(transformed)