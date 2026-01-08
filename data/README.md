
# Intelligent Mutual Fund Prospectus Document Processing (UC381)

## Quickstart
```bash
git clone <your-repo> && cd mf-prospectus-ai
python -m venv .venv && .\.venv\Scripts\activate    # Windows PowerShell
pip install -r requirements.txt

# Set GCP credentials (one of):
gcloud auth application-default login
# or set GOOGLE_APPLICATION_CREDENTIALS to your service-account key path

# Create .env from template and update values
copy .env.example .env
