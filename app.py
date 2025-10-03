import streamlit as st
from io import StringIO
import unittest
from domain import reorder_point

st.set_page_config(page_title="ROP Inventario", page_icon="📦", layout="centered")
st.title("📦 Punto de reorden (ROP) con stock de seguridad")

st.markdown(
    """
**Fórmula**  
`ROP = ceil(demanda_diaria * LT + Z * sigma * sqrt(LT))` con `LT = ceil(lead_time_days)`.

**Reglas**  
- Todos los parámetros deben ser **>= 0**.  
- El resultado es un entero **>= 0**.
    """
)

with st.form("rop_form"):
    c1, c2 = st.columns(2)
    with c1:
        dd = st.number_input("Demanda diaria", min_value=0.0, value=50.0, step=1.0)
        sd = st.number_input("Sigma demanda", min_value=0.0, value=10.0, step=0.5)
    with c2:
        lt = st.number_input("Lead time (días)", min_value=0.0, value=2.0, step=0.1)
        z  = st.number_input("Z (nivel de servicio)", min_value=0.0, value=1.65, step=0.01)
    submitted = st.form_submit_button("Calcular ROP")

if submitted:
    try:
        rop = reorder_point(dd, lt, sd, z)
        st.success(f"ROP recomendado: {rop} unidades")
    except Exception as e:
        st.error(str(e))

st.divider()
st.subheader("🧪 Pruebas unitarias (unittest)")

if st.button("Run tests"):
    stream = StringIO()
    suite = unittest.defaultTestLoader.discover(".", pattern="test_*.py")
    runner = unittest.TextTestRunner(stream=stream, verbosity=2)
    result = runner.run(suite)
    st.text(stream.getvalue())
    st.write(f"""
**Resumen**  
- Passed: {result.wasSuccessful()}  
- Ran: {result.testsRun}  
- Failures: {len(result.failures)}  
- Errors: {len(result.errors)}
""")
