# How to Run the PDF Q&A Project

A quick reference guide for running the project, using the virtual environment, and understanding the current pipeline flow.

---

## 1. Go to the Project Folder

Open PowerShell and move into the project root:

```powershell
cd d:\my_study\Python_topics\capstone_project\pdf_qa
```

---

## 2. Virtual Environment (`venv`)

Always activate the virtual environment before running any Python command so the project uses its own installed packages.

### Activate
```powershell
.\venv\Scripts\Activate
```
When active, you will see `(venv)` at the beginning of your terminal prompt.

### Deactivate
```powershell
deactivate
```

### First-Time Setup (if creating `venv` from scratch)
```powershell
python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt
```

> **Windows PowerShell Note:** If Windows blocks running `Activate`, run this once in PowerShell:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

---

## 3. Environment Configuration (`.env`)

The scripts read `FILE_PATH` from `.env` (for example, `data\raw\sample-local-pdf.pdf`).

If `.env` does not exist yet:
1. Copy `.env.example` to `.env`.
2. Set `FILE_PATH` to a PDF inside `data/raw/`.
3. Never commit `.env` to Git.

---

## 4. Run Commands

Run modules from the `pdf_qa` root folder using `python -m` (module mode).

> **Why `python -m`?**
> Using `-m` tells Python to run from the project root so imports like `from src.ingestion.extractor import extract_pdf` work properly.

### Run the Full Pipeline (Extract → Clean → Chunk)
```powershell
python -m src.processing.pipeline
```

### Run Individual Steps
```powershell
# Sprint 2: Extract raw text and metadata from PDF
python -m src.ingestion.extractor

# Sprint 3: Test page text cleaning on sample text
python -m src.processing.cleaner

# Sprint 4: Test text chunking with overlap on sample text
python -m src.processing.chunker
```

---

## 5. Current Pipeline Flow (Sprints 1–4)

```text
PDF file (data/raw/...)
   │
   ▼  src/ingestion/extractor.py  →  extract_pdf()
File metadata (filename, file_size, file_hash, page_count) + raw pages
   │
   ▼  src/processing/cleaner.py   →  clean_page()
Cleaned page text (empty pages skipped)
   │
   ▼  src/processing/chunker.py   →  chunk_text()
Overlapping text chunks (chunk_size=500, overlap=100)
   │
   ▼  src/processing/pipeline.py  →  run_pipeline()
Single dictionary with metadata + flat list of chunks
```
