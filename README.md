# Predictive Maintenance AI

Compare two industrial machine learning tasks using simulated data. A Streamlit dashboard trains random forests on demand, displays feature importance and exports evaluation results. Models remain in session memory.

## Experiments

| Task | Evaluation design | Metrics |
| --- | --- | --- |
| Current failure detection | AI4I stratified 80/20 split, decision threshold 0.5 | Average precision, precision, recall, prevalence |
| Remaining useful life | NASA C-MAPSS official split, final observed cycle per test engine | MAE and RMSE in cycles |

The classifier excludes identifiers and failure-mode labels. It adds temperature difference and mechanical power. Its score is uncalibrated and describes the current reading. The regressor learns cycles remaining from cycle number, operating settings and sensors. For future tuning, split training engines by ID before using the official test set.

## Prepare the data

- Download [AI4I 2020 from UCI](https://doi.org/10.24432/C5HS5C) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and extract `data/ai4i2020.csv`.
- Download [NASA C-MAPSS](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data) and place `train_FD001.txt`, `test_FD001.txt` and `RUL_FD001.txt` in `data/NASA_CMAPSS/`. Repeat for FD002 through FD004 as needed.

Select an experiment and click **Entrenar y evaluar localmente**. Unit tests use synthetic rows. No benchmark results are claimed. This prototype is for education and should not guide maintenance decisions.

## Local setup

Use Python 3.13 in a dedicated environment. Data files are excluded from Git. The interface is in Spanish.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8503 --browser.gatherUsageStats false
```

Initial implementation. Automated tests have not been run for this release.