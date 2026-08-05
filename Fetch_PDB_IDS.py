import os
import requests
import pandas as pd

# RCSB Search v2 API Endpoint
SEARCH_URL = "https://search.rcsb.org/rcsbsearch/v2/query"

# Example RCSB Search Query (e.g., retrieve human structures resolved by X-ray)
QUERY_PAYLOAD = {
    "query": {
        "type": "terminal",
        "service": "text",
        "parameters": {
            "attribute": "rcsb_entity_source_organism.taxonomy_lineage.name",
            "operator": "exact_match",
            "value": "Homo sapiens"
        }
    },
    "return_type": "entry",
    "request_options": {
        "paginate": {
            "start": 0,
            "rows": 25
        }
    }
}

def fetch_pdb_ids(payload: dict) -> list:
    """Sends query to RCSB Search API and returns a list of PDB IDs."""
    response = requests.post(SEARCH_URL, json=payload)
    response.raise_for_status()
    results = response.json()
    return [x["identifier"] for x in results.get("result_set", [])]

def save_to_csv(pdb_ids: list, filename: str = "pdb_identifiers.csv") -> pd.DataFrame:
    """Saves PDB IDs to a CSV file and prints a summary."""
    df = pd.DataFrame(pdb_ids, columns=["PDB_ID"])
    df.to_csv(filename, index=False)
    print(f"Saved {len(df)} structures to {filename}.")
    print("\nFirst 5 entries:")
    print(df.head())
    print(f"\nDataFrame shape: {df.shape}")
    return df

if __name__ == "__main__":
    ids = fetch_pdb_ids(QUERY_PAYLOAD)
    save_to_csv(ids, "pdb_results.csv")