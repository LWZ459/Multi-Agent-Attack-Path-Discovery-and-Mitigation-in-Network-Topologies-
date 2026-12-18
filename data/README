# Data Directory

This folder contains the smaller CICIDS2017 dataset subset used for our experiments, so the code can be run without downloading the full 200+ MB archive.

### Included Data
- `capture_bf_cleaned.csv` (~4.9 MB) — Cleaned Brute Force attack traffic from the **Enriched CICIDS2017 Web Attacks Dataset** (Zenodo).
- *(Optional)* `sample_friday_ddos.csv` / `sample_thursday_infiltration.csv` — Small row samples from the original CICIDS2017 daily CSVs for reference.

### How It Is Used
Our script `src/data_loader.py` reads the CSV, extracts `Destination Port` and `Label`, and calculates a real attack ratio per port:

```python
risk_score = (number of flows labeled as attack) / (total flows on that port)
```

This ratio is assigned to network graph edges in `src/graph_builder.py`.

### Data Source
- **Official CICIDS2017 Dataset:** Canadian Institute for Cybersecurity, University of New Brunswick  
  https://www.unb.ca/cic/datasets/ids-2017.html
- **Smaller Enriched Subset (Zenodo):**  
  https://zenodo.org/records/22330225 *(or the exact Zenodo record URL you downloaded from)*

### Running with the Data
In `src/main.py`, set:
```python
risk_scores = get_port_risk_scores('data/capture_bf_cleaned.csv')
```
Then run:
```bash
python src/main.py
```

If the file is missing, `data_loader.py` falls back to default port risk scores so the environment still runs.

---
