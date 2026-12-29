# Uso local en Windows

Desde esta carpeta, cuando quieras probar el proyecto, crea un entorno independiente en PowerShell. La instalación inicial necesita acceso a los paquetes.

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -m unittest discover
    .\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8503 --browser.gatherUsageStats false

Python 3.12 es una versión sugerida. La carpeta data se conserva localmente y queda excluida de Git. Revisa las fuentes y licencias antes de redistribuir datos.