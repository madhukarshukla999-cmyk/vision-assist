# Vision-Assist

AI-based wearable system that recognises Indian currency notes and speaks the
denomination to visually impaired users. B.Tech CSE major project,
Maa Pateshwari Devi Rajkiya Engineering College, Gonda (AKTU).

Classes: `background`, ₹10, ₹20, ₹50, ₹100, ₹200, ₹500.

## Repository layout

| Path | Contents |
|---|---|
| `src/labels.py` | Class list, spoken text, folder-name → label mapping |
| `src/dataset.py` | Find images, remove duplicates, stratified train/val/test split |
| `src/decision.py` | Confidence-threshold logic (what the user hears) |
| `tests/` | Unit tests (`pytest`) |
| `notebooks/01_train_baseline.ipynb` | Colab notebook: data → MobileNetV2 → evaluation → TFLite INT8 |
| `tools/build_notebook.py` | Regenerates the notebook from `src/` so both stay in sync |
| `docs/data_collection_protocol.md` | How the team photographs the INR dataset |
| `docs/progress_report_01.md` | Progress report 1 |

## Train the model (Google Colab)

1. Open <https://colab.research.google.com>, choose **File > Open notebook > GitHub**
   (tick "Include private repos" if the repo is private), and open
   `notebooks/01_train_baseline.ipynb`. Or download the file and use **File > Upload notebook**.
2. **Runtime > Change runtime type > T4 GPU**.
3. **Runtime > Run all**. It takes about 15–25 minutes and downloads `results.zip` at the end.

## Run the tests (laptop)

```bash
pip install pytest
python -m pytest
```

If you change anything in `src/`, run `python tools/build_notebook.py` to update the notebook.
