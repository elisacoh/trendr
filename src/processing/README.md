# Processing – Data Cleaning & Enrichment

This module processes raw data into a clean, usable format.

## Files
- `preprocessor.py`: Text normalization, tokenization, and keyword extraction.
- `sentiment.py`: Analyzes sentiment using VADER/TextBlob or a transformer.
- `clustering.py`: Groups similar signals using embedding + clustering (UMAP + HDBSCAN, etc.).

## Workflow
Raw → Cleaned → Enriched → Clustered → Scored

## Output
Processed records are saved to `data/processed/` or passed to the scoring engine.

