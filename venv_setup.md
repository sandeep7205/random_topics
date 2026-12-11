# 1. Python Virtual Environment (venv) Guide## 1. Setting Up the Virtual Environment
To create a new virtual environment, open your terminal, navigate to your project directory, and run the following command:

```powershell
python -m venv venv
```

Note: The second venv is the name of the folder where your virtual environment files will live. You can name it anything, but venv is the standard convention.
# 2. Activating the Virtual Environment
Before you can use the environment, you must activate it. The command depends on your operating system and the terminal type you are using.
## Windows

* PowerShell:
```powershell
venv\Scripts\Activate.ps1
```

(If you get a script execution error, run Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process first)
* Command Prompt (cmd):
```powershell
venv\Scripts\activate.bat
```
* Git Bash:
```powershell
source venv/Scripts/activate
```

## macOS / Linux

* Bash/Zsh Terminal:
```powershell
source venv/bin/activate
```

💡 How to know it worked: Once activated, you will see the name of your environment in parentheses (venv) at the very beginning of your terminal prompt line.

# 3. Installing Packages & Managing Dependencies
Once your virtual environment is active, any package you install will be contained entirely within this environment, keeping your global system clean.
## Installing a Specific Package
To install a single library (for example, requests), use:
```powershell
pip install requests
```
## Creating a requirements.txt File
To share your project with others or back up your dependencies, save a list of your installed packages to a text file:
```powershell
pip freeze > requirements.txt
```
## Installing from an Existing requirements.txt
If you are downloading a project that already has a list of dependencies, you can install all of them at once by running:
```powershell
pip install -r requirements.txt
```

## Verify
```powershell
pip list
```

# 4. Deactivating the Virtual Environment
When you are finished working on your project and want to return to your global system Python configuration, simply type this single command from any directory in your terminal:
```powershell
deactivate
```

---

# 5. Running Python Files: Normal Script vs. Module (`-m`)

## How to Make a Folder a Module (Package)
To run files inside folders using `python -m`, organize your project like this:

```text
my_project/                 <-- Run commands from here (project root)
├── src/
│   ├── __init__.py         <-- Marks src/ as a Python package
│   ├── ingestion/
│   │   ├── __init__.py     <-- Marks ingestion/ as a sub-package
│   │   └── extractor.py
│   └── processing/
│       ├── __init__.py     <-- Marks processing/ as a sub-package
│       └── pipeline.py
```

### Steps to make it work with `-m`:
1. **Add `__init__.py` files:** Put an `__init__.py` file (it can be empty) inside every folder you want to import from or run with `-m`.
2. **Use `if __name__ == "__main__":`:** Put test or run code inside this block so it only runs when you execute the file directly, not when another file imports it.
3. **Run from the project root:** Always `cd` to the main project folder (`my_project/`), not inside `src/`.
4. **Use dots instead of slashes, and remove `.py`:**
   ```powershell
   python -m src.processing.pipeline
   ```

---

## Difference Between Normal `.py` Run and Module (`-m`) Run

| Feature | Normal Run (`python src/processing/pipeline.py`) | Module Run (`python -m src.processing.pipeline`) |
|---|---|---|
| **How Python treats the file** | Runs it as a standalone single script | Runs it as part of a package |
| **Where Python looks for imports** | Starts in the file's own folder (`src/processing/`) | Starts in your current terminal folder (project root `my_project/`) |
| **Package imports (`from src.ingestion...`)** | Often fails with `ModuleNotFoundError: No module named 'src'` | Works cleanly because Python sees `src/` from the root |
| **Relative imports (`from ..ingestion...`)** | Fails with `ImportError: attempted relative import with no known parent package` | Works cleanly because Python knows the parent package (`src`) |
| **Value of `__package__`** | `None` | `'src.processing'` |
| **Value of `__name__`** | `'__main__'` | `'__main__'` |
| **When to use** | Simple one-file scripts with no project folder imports | Multi-folder projects where files import from other folders |

### Quick Example
Inside `src/processing/pipeline.py`:
```python
from src.ingestion.extractor import extract_pdf
```
- If you run `python src/processing/pipeline.py`, Python starts inside `src/processing/` and cannot find `src` → **Error**.
- If you run `python -m src.processing.pipeline` from the project root, Python starts at the project root, finds `src`, and runs smoothly → **Works**.
