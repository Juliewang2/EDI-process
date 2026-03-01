# 🚀 EDI Processing Platform – ETL & Data Integration Pipeline

This project is a simplified **EDI (Electronic Data Interchange) processing engine** designed to simulate real-world logistics data integration systems.

It was built to demonstrate the design of a **data pipeline combining API ingestion, ETL processing, multi-threading, database integration, and automated testing**.

---

## 🎯 Features

- 📥 REST API for file ingestion (Flask)
- 📄 Multi-format EDI support: XML / JSON / CSV
- 🔄 ETL pipeline (Extract – Transform – Load)
- ⚙️ Data transformation & validation layer
- 🧵 Multi-thread processing (ThreadPoolExecutor)
- 🗄️ SQL database storage (SQLite)
- 🧪 Automated unit tests (pytest)
- 🧾 Logging system for monitoring pipeline activity

---

## 🧠 Architecture
Client File Upload
↓
REST API
↓
Parser Layer
↓
Transformation Layer
↓
ETL Engine
↓
SQL Database
↓
Logging

---

## 🛠️ Tech Stack

- Python 3
- Flask (REST API)
- SQLite (Database)
- pytest (Testing)
- logging (Monitoring)
- concurrent.futures (Multi-threading)

---

## ▶️ How to Run

###1. Install dependencies
```bash
pip install -r requirements.txt
###2. Run API server
python -m app.api
###3. Upload a file(open new window)
curl -X POST -F "file=@data/shipment.xml" http://127.0.0.1:5000/upload
###4.Run Tests
pytest
####Database Output
## Database Output
| order_id | client | city | weight | priority |
1001	Amazon	LYON	12.5	HIGH
1002	DHL	PARIS	8.2	NORMAL
####Author
Jiayi Wang – INSA Lyon – Informatique
