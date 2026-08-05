## 🧬 RCSB PDB ID Extractor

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

## 🚀 Quick Start

### 1. Configure Search Query
Replace  `'Your Query in JSON format from the RCSB website'` to define your RCSB Search JSON payload.


```python
import requests
import pandas as pd

SEARCH_URL = "https://search.rcsb.org/rcsbsearch/v2/query"

query = {"query": 'Your Query in JSON format from the RCSB website'}

response = requests.post(SEARCH_URL, json=query)
response.raise_for_status()

results = response.json()

ids = [x["identifier"] for x in results.get("result_set", [])]

print(f"Found {len(ids)} structures.")

df = pd.DataFrame(ids, columns=["PDB_ID"])
df.to_csv("all_alpha_proteins.csv", index=False)

print(df.head())
```

---

### 2. Copy the python script and paste it in Google Colab and run

---

### 3.Example query 

```python
query = {"query" : {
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

## What This Specific Query Filters For:
1. Experimental Method: Solved via X-RAY DIFFRACTION.
2. Keywords: Contains protein in PDB structure keywords.
3. SCOP Classification: Belongs to the "All alpha proteins" structural class.
4. Exclusions: Excludes structures classified as "Membrane and cell surface proteins and peptides".

---

### 4. Output Preview
```text

  PDB_ID
0   4HHB
1   1AON
2   2HMB
3   3INS
4   1TUP
```