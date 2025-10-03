# ex2 — Punto de reorden (ROP) con stock de seguridad (Streamlit + unittest)

`ROP = ceil(demanda_diaria * LT + Z * sigma * sqrt(LT))` donde `LT = ceil(lead_time_days)`.

## Estructura
```
ex2/
├─ app.py
├─ domain.py
├─ test_domain.py
├─ requirements.txt
└─ .gitignore
```

## Ejecutar localmente
```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows
# source .venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
streamlit run app.py
```

## Despliegue en Streamlit Community Cloud
- Repo GitHub con esta carpeta `ex2/`.
- **Main file path**: `ex2/app.py`.
