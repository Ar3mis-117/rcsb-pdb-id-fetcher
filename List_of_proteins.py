import requests
import pandas as pd

SEARCH_URL = "https://search.rcsb.org/rcsbsearch/v2/query"

query = {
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

response = requests.post(SEARCH_URL, json=query)
response.raise_for_status()

results = response.json()

ids = [x["identifier"] for x in results.get("result_set", [])]

print(f"Found {len(ids)} structures.")

df = pd.DataFrame(ids, columns=["PDB_ID"])
df.to_csv("all_alpha_proteins.csv", index=False)

print(df.head())
df.shape