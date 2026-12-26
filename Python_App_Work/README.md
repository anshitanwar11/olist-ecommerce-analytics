# Olist app

Run in the VS Code terminal, from this folder:

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    streamlit run app.py

Login: `anshi` / `Olist@2026` (change it in `.streamlit/secrets.toml`).

For online publishing: `data/extracts` must be in the repository (check file sizes are under 100 MB) and the login goes in the host's Secrets box.

## Deploy
1. Upload everything in this folder to a GitHub repository, except `.venv` and `.streamlit/secrets.toml`.
2. On share.streamlit.io choose the repository and set the main file to `app.py`.
3. Under Advanced settings, Secrets, paste:

       [users]
       anshi = "your-password"
