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

## What This Specific Query Filters For:
1. Experimental Method: Solved via X-RAY DIFFRACTION.
2. Keywords: Contains protein in PDB structure keywords.
3. SCOP Classification: Belongs to the "All alpha proteins" structural class.
4. Exclusions: Excludes structures classified as "Membrane and cell surface proteins and peptides".


```python
import pandas as pd
import requests

SEARCH_URL = "https://search.rcsb.org/rcsbsearch/v2/query"

QUERY_PAYLOAD = {
    "query": {
  "query": {
    "type": "group",
    "logical_operator": "and",
    "nodes": [
      {
        "type": "group",
        "nodes": [
          {
            "type": "terminal",
            "service": "text",
            "parameters": {
              "attribute": "exptl.method",
              "operator": "exact_match",
              "negation": False,
              "value": "X-RAY DIFFRACTION"
            }
          },
          {
            "type": "terminal",
            "service": "text",
            "parameters": {
              "attribute": "struct_keywords.pdbx_keywords",
              "operator": "contains_phrase",
              "negation": False,
              "value": "protein"
            }
          },
          {
            "type": "group",
            "label": "__refinements__",
            "logical_operator": "and",
            "nodes": [
              {
                "type": "group",
                "logical_operator": "and",
                "nodes": [
                  {
                    "type": "terminal",
                    "service": "text",
                    "parameters": {
                      "attribute": "rcsb_polymer_instance_annotation.annotation_lineage.name",
                      "operator": "exact_match",
                      "negation": False,
                      "value": "All alpha proteins"
                    }
                  },
                  {
                    "type": "terminal",
                    "service": "text",
                    "parameters": {
                      "attribute": "rcsb_polymer_instance_annotation.type",
                      "operator": "exact_match",
                      "value": "SCOP",
                      "negation": False
                    }
                  }
                ],
                "label": "nested-attribute"
              },
              {
                "type": "group",
                "logical_operator": "or",
                "nodes": [
                  {
                    "type": "terminal",
                    "service": "text",
                    "parameters": {
                      "attribute": "rcsb_polymer_instance_annotation.annotation_lineage.name",
                      "operator": "exact_match",
                      "negation": True,
                      "value": "Membrane and cell surface proteins and peptides"
                    }
                  },
                  {
                    "type": "terminal",
                    "service": "text",
                    "parameters": {
                      "attribute": "rcsb_polymer_instance_annotation.type",
                      "operator": "exact_match",
                      "value": "SCOP",
                      "negation": True
                    }
                  }
                ],
                "label": "nested-attribute"
              }
            ]
          }
        ],
        "logical_operator": "and"
      }
    ],
    "label": "text"
  },
  "return_type": "entry",
  "request_options": {
    "paginate": {
      "start": 0,
      "rows": 5000
    },
    "results_content_type": [
      "experimental"
    ],
    "sort": [
      {
        "sort_by": "score",
        "direction": "desc"
      }
    ],
    "scoring_strategy": "combined"
  }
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