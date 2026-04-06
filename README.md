# Character-Level GPT for Poetry Generation

A decoder-only Transformer trained character-by-character on a public-domain English poetry corpus. The model learns to generate poetry by predicting one character at a time, and the project analyses which structural properties of the corpus (line length, meter, stanza form, rhyme) re-emerge in the generated text.

## Quick Start

**1. Corpus preprocessing**

```bash
python corpus_preprocessing.py
```

Reads `data/poem_texts_resiliparse.zip`, decodes and cleans all poem files, and writes the processed corpus to `data/corpus.txt`. The train/val split is performed at poem level inside the notebook.

**2. Run the notebooks**

The two notebooks can be run on Google Colab (GPU recommended) or locally. Each notebook contains a setup cell that detects the environment and sets paths accordingly.

| Notebook | Sections | Content |
|----------|----------|---------|
| `lab3_notebook_1-4.ipynb` | 0 – 4 | Environment setup, corpus analysis, tokenizer, model architecture, baseline training |
| `lab3_notebook_5-7.ipynb` | 5 – 7 | FlashAttention benchmark, hyperparameter exploration, poem generation and structural analysis |

Run them in order: complete notebook 1–4 before starting 5–7, as the second notebook loads the baseline checkpoint produced by the first.

**Colab:** Open each notebook in Google Colab, select a T4 GPU runtime, and run all cells. Checkpoints are backed up to Google Drive automatically.

**Local:** Install dependencies with `pip install -r requirements.txt` and run with Jupyter. A GPU is required for training; CPU is sufficient for inspecting outputs and running analysis cells.

## Project Structure

```
character-level-gpt/
├── data/                             # Corpus data
├── runs/                             # Logs
├── generated/                        # Generated poem samples (.txt)
├── plots/                            # Training curves and analysis figures (.png)
├── lab3_notebook_1-4.ipynb           # Sections 1–4: setup, corpus, model, training
├── lab3_notebook_5-7.ipynb           # Sections 5–7: benchmarks, HP search, generation
├── corpus_preprocessing.py           # Corpus extraction and cleaning script
└── README.md
```

Each `runs/*/log.csv` records step-by-step train loss, validation loss, and bits-per-character. Generated poetry samples are in `generated/`. Training curves, hyperparameter comparisons, and structural analysis plots are in `plots/`.
