🧬 RCSB PDB ID Extractor

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![API: RCSB v2](https://img.shields.io/badge/API-RCSB_Search_v2-green.svg)](https://search.rcsb.org/)
[![Code Style: Black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A streamlined Python tool designed to programmatically query the **RCSB Protein Data Bank (PDB) Search API v2**, parse complex structural queries, and export matching PDB identifiers directly to structured CSV datasets for bioinformatic analysis.

---

## 📸 Overview Workflow

```text
+-----------------------+     POST Request     +-----------------------+
|  Custom Search Query  | -------------------> |    RCSB Search API    |
|   (JSON Payload)      |                      |      (v2 Endpoint)    |
+-----------------------+                      +-----------------------+
                                                           |
                                                           v
+-----------------------+      Pandas Export   +-----------------------+
| CSV Output Dataset    | <------------------- | Parsed PDB Identifiers|
| (e.g. 4HHB, 1AON...)  |                      | (List / Dataframe)    |
+-----------------------+                      +-----------------------+
```

---


## ✨ Features

- **⚡ Fast Querying**: Direct interface with RCSB's high-performance REST API.
- **🎯 Dynamic Payloads**: Fully customizable JSON search parameters (Organisms, Resolution, Experimental Methods, etc.).
- **📊 Pandas Integration**: Automatically formats identifiers into structured DataFrames and CSV files.
- **🛡️ Robust Error Handling**: Built-in HTTP status checking and error handling via `requests`.

---

## 🛠️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/rcsb-pdb-extractor.git
cd rcsb-pdb-extractor
```

### 2. Set Up Virtual Environment (Recommended)
```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🚀 Quick Start

### 1. Configure Search Query
Edit `fetch_pdb_ids.py` to define your RCSB Search JSON payload.

```python
import pandas as pd
import requests

SEARCH_URL = "https://search.rcsb.org/rcsbsearch/v2/query"

# Example: Retrieve Homo sapiens structures with X-Ray Resolution < 2.5 Å
QUERY_PAYLOAD = {
    "query": {
        "type": "group",
        "logical_operator": "and",
        "nodes": [
            {
                "type": "terminal",
                "service": "text",
                "parameters": {
                    "attribute": "rcsb_entity_source_organism.taxonomy_lineage.name",
                    "operator": "exact_match",
                    "value": "Homo sapiens",
                },
            },
            {
                "type": "terminal",
                "service": "text",
                "parameters": {
                    "attribute": "rcsb_entry_info.diffrn_resolution_high.value",
                    "operator": "less_or_equal",
                    "value": 2.5,
                },
            },
        ],
    },
    "return_type": "entry",
    "request_options": {
        "paginate": {"start": 0, "rows": 50},
        "results_content_type": ["experimental"],
    },
}
```

### 2. Run Script
```bash
python fetch_pdb_ids.py
```

### 3. Output Preview
```text
[INFO] Successfully queried RCSB Search API.
[INFO] Found 50 structures matching criteria.
[INFO] Data saved to 'pdb_identifiers.csv'.

  PDB_ID
0   4HHB
1   1AON
2   2HMB
3   3INS
4   1TUP
```