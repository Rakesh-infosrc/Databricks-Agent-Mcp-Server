# Databricks Vector Search Setup

This project automates the creation of a Databricks Vector Search Endpoint and Index.

## How to Run

Follow these step-by-step instructions to set up your environment and run the code:

### 1. Create and Activate a Virtual Environment
It's recommended to run this in an isolated Python virtual environment.

**On Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Requirements
Install the required Databricks packages by running:
```bash
pip install -r requirements.txt
```

### 3. Setup your Credentials
Create a file named `.env` in this folder and add your Databricks connection details:
```ini
DATABRICKS_HOST="https://<your-workspace-url>.cloud.databricks.com"
DATABRICKS_TOKEN="dapi..."
```

### 4. Run the Main Script
You can run the main script for either the `dev` or `demo` environment. This will automatically create your vector search endpoint and the delta-sync index.

```bash
python main.py dev
```
*(or use `python main.py demo`)*

---

## How to Delete / Cleanup
If you need to delete the created Endpoint and Index, simply use the delete script:

```bash
python delete.py
```
*(Note: Be sure to verify the names of the endpoint and index inside the `delete.py` file before running it).*
