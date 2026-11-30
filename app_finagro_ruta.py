import re
from io import BytesIO
import requests
import pandas as pd
import plotly.express as px
import streamlit as st
from bs4 import BeautifulSoup

from finagro_clasificador import clasificar, umbrales

st.set_page_config(layout="wide", page_title="Ruta FINAGRO", page_icon="🌱")

VERDE = "rgb(120,154,61)"
st.markdown(f"""
<style>
.block-container {{padding-top: 1rem; padding-bottom: 2rem;}} .stApp {{background:#fff !important; font-family:"Segoe UI","Helvetica Neue",sans-serif;}} .main-title {{color:{VERDE}; font-size:2.2rem; font-weight:700; line-height:1.25; margin:15px 0 0;}} .sub-title {{color:#4a4a4a; font-size:1.05rem; margin:-5px 0 20px;}} div.stButton > button {{background-color:{VERDE}; color:white; font-size:18px; font-weight:700;
    height:56px; border-radius:10px; border:none;}} div.stButton > button:hover {{background-color:rgb(100,134,41); color:white;}} div[data-testid="stNumberInput"] input {{font-size:24px !important; font-weight:700 !important; color:#002646 !important;}} .label-calculadora {{font-size:17px; font-weight:600; color:{VERDE}; margin-bottom:8px;}} .reglas table {{font-size:16px; width:100%;}} .reglas th {{text-align:center;}} </style> """, unsafe_allow_html=True)

# ======================================================================
# CONFIG: map your df columns and the calculator's output to df groups # ======================================================================
COL = {
    "grupo": "grupo",
    "tasa_cliente": "tasa_cliente",
    "tasa_banco": "tasa_banco",
    "segmento": "segmento",
    "inversion": "que_invertir",
    "recurso": "tipo_recurso",
}
# calculator 
#result  ->  value used in df[COL["grupo"]]  (edit the right side) 
GROUP_MAP = {
    "Pequeño Productor de Ingresos Bajos": "Pequeño Productor de Ingresos Bajos",
    "Pequeño Productor": "Pequeño Productor",
    "Mediano Productor": "Mediano Productor",
    "Gran Productor": "Gran Productor",
    "MIPYMES Rurales Microempresa": "MIPYMES Rurales Microempresa", }

# ======================================================================
# UVB
# ======================================================================
@st.cache_data(ttl=60 * 60 * 12)
def obtener_uvb():
    try:
        r = requests.get("https://nam02.safelinks.protection.outlook.com/?url=https%3A%2F%2Fuvb.com.co%2F&data=05%7C02%7Cvbarahona%40finagro.com.co%7C0988e2513b4b49057ecd08df4edbe715%7C71f449f739af46faa0fad8f80dcff063%7C0%7C0%7C639316378535838763%7CUnknown%7CTWFpbGZsb3d8eyJFbXB0eU1hcGkiOnRydWUsIlYiOiIwLjAuMDAwMCIsIlAiOiJXaW4zMiIsIkFOIjoiTWFpbCIsIldUIjoyfQ%3D%3D%7C0%7C%7C%7C&sdata=2aI6f4%2B7A1IrsCNQvnnwNXt4H0pMuNFu4zDofztgTZc%3D&reserved=0", headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        c = soup.select_one("#genesis-content article > div > div:nth-of-type(1) > div:nth-of-type(1)")
        if not c:
            raise ValueError("No fue posible localizar el contenedor UVB")
        parts = c.get_text("\n", strip=True).split("\n")
        title = parts[0] if len(parts) > 0 else ""
        value = parts[1] if len(parts) > 1 else ""
        resolution = parts[2] if len(parts) > 2 else ""
        link = c.find("a")
        return {
            "title": title, "value": value, "uvb": int(re.sub(r"\D", "", value)),
            "resolution_title": link.get_text(strip=True) if link else resolution,
            "resolution_url": link.get("href") if link else "",
            "origen": "Página web UVB",
        }
    except Exception as e:
        return {
            "title": "Valor UVB 2026 Colombia", "value": "$12.110", "uvb": 12110,
            "resolution_title": "No fue obtenida de la página web",
            "resolution_url": "https://nam02.safelinks.protection.outlook.com/?url=https%3A%2F%2Fwww.minhacienda.gov.co%2Fnormativa%2Fresoluciones-y-circulares%2F2025%2F-%2Fdocument_library%2Frcan%2Fview_file%2F2986275&data=05%7C02%7Cvbarahona%40finagro.com.co%7C0988e2513b4b49057ecd08df4edbe715%7C71f449f739af46faa0fad8f80dcff063%7C0%7C0%7C639316378535855193%7CUnknown%7CTWFpbGZsb3d8eyJFbXB0eU1hcGkiOnRydWUsIlYiOiIwLjAuMDAwMCIsIlAiOiJXaW4zMiIsIkFOIjoiTWFpbCIsIldUIjoyfQ%3D%3D%7C0%7C%7C%7C&sdata=gohUQJINsWi%2BEEbih%2BRx6YnWdaCWP05f1VJJJf8F4zY%3D&reserved=0",
            "origen": "No fue obtenida de la página web", "error": str(e),
        }

data = obtener_uvb()
uvb = data["uvb"]

# Thresholds (from the standalone classifier module) U = umbrales(uvb) ingreso_bajo, ingreso_medio, ingreso_alto = U["ingreso_bajo"], U["ingreso_medio"], U["ingreso_alto"] activo_bajo, activo_medio = U["activo_bajo"], U["activo_medio"] ingreso_mipyme, activo_mipyme = U["ingreso_mipyme"], U["activo_mipyme"] monto_bajo_mipyme, monto_alto_mipyme = U["monto_bajo_mipyme"], U["monto_alto_mipyme"]

# ======================================================================
# Helpers: row count, labels, export
# ======================================================================
def etiqueta(d):
    return (d[COL["segmento"]].astype(str) + " · " + d[COL["inversion"]].astype(str)
            + " · " + d[COL["recurso"]].astype(str))

def mostrar_conteo(n, n_grupo):
    st.metric("📊 Número de resultados", f"{n:,}",
              delta=f"de {n_grupo:,} productos del grupo", delta_color="off")
    if n == 0:
        st.error("0 resultados con estos filtros: amplía o quita algún filtro.")

def botones_exportar(d, key):
    d = d.sort_values(COL["tasa_cliente"]).reset_index(drop=True)
    st.caption(f"Se exportan {len(d):,} filas.")
    c1, c2 = st.columns(2)
    c1.download_button("⬇️ Descargar CSV", d.to_csv(index=False).encode("utf-8-sig"),
                       "ruta_finagro.csv", "text/csv", key=f"csv_{key}", use_container_width=True)
    buf = BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as w:
        d.to_excel(w, index=False, sheet_name="Resultados")
    c2.download_button("⬇️ Descargar Excel", buf.getvalue(), "ruta_finagro.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                       key=f"xlsx_{key}", use_container_width=True)

# ======================================================================
# State
# ======================================================================
S = st.session_state
S.setdefault("step", 1)
S.setdefault("opciones", [])   # groups the calculator found
S.setdefault("grupo", None)
S.setdefault("sel", pd.DataFrame())

def go(step):
    S.step = step

# ======================================================================
# Data
# ======================================================================
@st.cache_data
def load_data(file=None):
    if file is not None:
        return pd.read_excel(file) if file.name.endswith("xlsx") else pd.read_csv(file)
    import numpy as np
    rng = np.random.default_rng(1)
    n = 200
    return pd.DataFrame({
        COL["grupo"]: rng.choice(list(GROUP_MAP.values())[:4], n),
        COL["segmento"]: rng.choice(["Programa A", "Programa B", "Programa C"], n),
        COL["inversion"]: rng.choice(["Maquinaria", "Siembra", "Ganado", "Infraestructura"], n),
        COL["recurso"]: rng.choice(["Capital de trabajo", "Inversión", "Normalización"], n),
        COL["tasa_cliente"]: rng.uniform(5, 14, n).round(2),
        COL["tasa_banco"]: rng.uniform(3, 10, n).round(2),
    })

with st.sidebar:
    st.header("Datos")
    up = st.file_uploader("Sube tu base de productos (csv/xlsx)", type=["csv", "xlsx"]) 
    df = load_data(up)

# ======================================================================
# Header
# ======================================================================
c1, c2 = st.columns([1, 3])
with c1:
    st.image("https://nam02.safelinks.protection.outlook.com/?url=https%3A%2F%2Fwww.finagro.com.co%2Fsites%2Fdefault%2Ffiles%2Flogo-front-finagro.png&data=05%7C02%7Cvbarahona%40finagro.com.co%7C0988e2513b4b49057ecd08df4edbe715%7C71f449f739af46faa0fad8f80dcff063%7C0%7C0%7C639316378535866011%7CUnknown%7CTWFpbGZsb3d8eyJFbXB0eU1hcGkiOnRydWUsIlYiOiIwLjAuMDAwMCIsIlAiOiJXaW4zMiIsIkFOIjoiTWFpbCIsIldUIjoyfQ%3D%3D%7C0%7C%7C%7C&sdata=ZrA4gBddOr4ICKNVImo6f0k731YwE0eu06ZHW5wzWVw%3D&reserved=0", width=180) with c2:
    st.markdown("""
    <h1 class="main-title">Ruta de productos FINAGRO 2026</h1>
    <div class="sub-title">⚠️ La clasificación es indicativa y no obliga a ninguna entidad a que se
    obtenga el mismo resultado cuando se registre el crédito.</div>
    """, unsafe_allow_html=True)

st.progress({1: 0.33, 2: 0.66, 3: 1.0}[S.step])

# ======================================================================
# STEP 1: calculator
# ======================================================================
if S.step == 1:
    if data["origen"] != "Página web UVB":
        st.warning(f"⚠️ Se utilizó el valor UVB por defecto ({data['uvb']:,}).")
    m1, m2 = st.columns(2)
    m1.metric(f"Valor UVB · {data['title']}", data["value"])
    if data["resolution_url"]:
        m2.link_button(data["resolution_title"], data["resolution_url"])

    with st.expander("📋 Reglas de clasificación"):
        reglas = pd.DataFrame([
            ["Pequeño Productor de Ingresos Bajos", f"≤ ${ingreso_bajo:,.0f}", f"≤ ${activo_bajo:,.0f}", "No aplica"],
            ["Pequeño Productor", f"> ${ingreso_bajo:,.0f} y ≤ ${ingreso_medio:,.0f}", f"≤ ${activo_bajo:,.0f}", "No aplica"],
            ["Mediano Productor", f"> ${ingreso_medio:,.0f} y ≤ ${ingreso_alto:,.0f}", f"≤ ${activo_medio:,.0f}", "No aplica"],
            ["Mediano Productor", f"≤ ${ingreso_medio:,.0f}", f"> ${activo_bajo:,.0f} y ≤ ${activo_medio:,.0f}", "No aplica"],
            ["Gran Productor", f"> ${ingreso_alto:,.0f}", "Cualquiera", "No aplica"],
            ["Gran Productor", f"≤ ${ingreso_alto:,.0f}", f"> ${activo_medio:,.0f}", "No aplica"],
            ["MIPYMES Rurales Microempresa", f"≤ ${ingreso_mipyme:,.0f}", f"≤ ${activo_mipyme:,.0f}",
             f"> ${monto_bajo_mipyme:,.0f} y < ${monto_alto_mipyme:,.0f}"],
        ], columns=["Clasificación", "Ingresos", "Activos", "Monto Crédito"])
        st.markdown(f'<div class="reglas">{reglas.to_html(index=False)}</div>', unsafe_allow_html=True)

    with st.container(border=True):
        st.subheader("🧮 1. Clasifica al productor")
        k1, k2, k3 = st.columns(3)
        with k1:
            st.markdown('<div class="label-calculadora">Ingresos Brutos Anuales</div>', unsafe_allow_html=True)
            ingresos = st.number_input("Ingresos", min_value=0.0, step=1_000_000.0, format="%.0f",
                                       label_visibility="collapsed")
        with k2:
            st.markdown('<div class="label-calculadora">Activos Totales</div>', unsafe_allow_html=True)
            activos = st.number_input("Activos", min_value=0.0, step=1_000_000.0, format="%.0f",
                                      label_visibility="collapsed")
        with k3:
            st.markdown('<div class="label-calculadora">Monto Crédito (para evaluar Mipymes)</div>',
                        unsafe_allow_html=True)
            monto_credito = st.number_input("Monto", min_value=0.0, step=1_000_000.0, format="%.0f",
                                            label_visibility="collapsed")

        if st.button("🚀 CLASIFICAR PRODUCTOR", use_container_width=True):
            monto = None if monto_credito == 0 else monto_credito
            opciones = clasificar(ingresos, activos, monto, uvb)
            S.opciones = opciones
            S.grupo = opciones[0]

    if S.opciones:
        if len(S.opciones) > 1:
            st.success("✅ Cumples más de una clasificación; elige con cuál explorar productos.")
            S.grupo = st.radio("Clasificación", S.opciones, index=S.opciones.index(S.grupo), horizontal=True)
        else:
            st.success(f"✅ {S.grupo}")
        st.button("Ver productos disponibles ➡", on_click=go, args=(2,), type="primary")

# ======================================================================
# STEP 2: explore options for the group
# ======================================================================
elif S.step == 2:
    g = GROUP_MAP.get(S.grupo, S.grupo)
    sub = df[df[COL["grupo"]] == g]
    st.subheader(f"🔎 2. Opciones para: {S.grupo}")
    if sub.empty:
        st.warning("No hay productos en la base para esta clasificación. Revisa GROUP_MAP.")

    f1, f2, f3 = st.columns(3)
    seg = f1.multiselect("Segmento (programa)", sorted(sub[COL["segmento"]].dropna().unique()))
    inv = f2.multiselect("¿Qué quieres invertir?", sorted(sub[COL["inversion"]].dropna().unique()))
    rec = f3.multiselect("Tipo de recurso", sorted(sub[COL["recurso"]].dropna().unique()))
    if seg: sub = sub[sub[COL["segmento"]].isin(seg)]
    if inv: sub = sub[sub[COL["inversion"]].isin(inv)]
    if rec: sub = sub[sub[COL["recurso"]].isin(rec)]

    n, n_grupo = len(sub), int((df[COL["grupo"]] == g).sum())
    m0, m1, m2, m3 = st.columns(4)
    with m0:
        mostrar_conteo(n, n_grupo)
    m1.metric("Mejor tasa cliente", f"{sub[COL['tasa_cliente']].min():.2f}%" if n else "-")
    m2.metric("Tasa cliente (prom.)", f"{sub[COL['tasa_cliente']].mean():.2f}%" if n else "-")
    m3.metric("Tasa banco (prom.)", f"{sub[COL['tasa_banco']].mean():.2f}%" if n else "-")

    if n:
        t1, t2, t3, t4, t5 = st.tabs(["🏆 Mejores opciones", "📊 Por segmento",
                                      "🔵 Cliente vs banco", "🌞 Sunburst", "📋 Tabla y exportar"])
        with t1:
            st.caption("Mejor = menor tasa al cliente.")
            top_n = st.slider("Cuántas opciones mostrar", 3, min(25, max(3, n)), min(10, max(3, n)))
            top = sub.assign(opcion=etiqueta(sub)).nsmallest(top_n, COL["tasa_cliente"])
            top = top.melt(id_vars="opcion", value_vars=[COL["tasa_cliente"], COL["tasa_banco"]],
                           var_name="tipo de tasa", value_name="tasa (%)")
            orden = top[top["tipo de tasa"] == COL["tasa_cliente"]].sort_values("tasa (%)")["opcion"]
            fig = px.bar(top, x="tasa (%)", y="opcion", color="tipo de tasa", barmode="group",
                         orientation="h", category_orders={"opcion": list(orden)})
            fig.update_layout(yaxis_title=None, height=120 + 45 * top_n, legend_title=None)
            fig.update_yaxes(autorange="reversed")
            st.plotly_chart(fig, use_container_width=True)
        with t2:
            res = (sub.groupby(COL["segmento"])
                      .agg(productos=(COL["tasa_cliente"], "size"),
                           cliente_min=(COL["tasa_cliente"], "min"),
                           cliente_prom=(COL["tasa_cliente"], "mean"),
                           banco_prom=(COL["tasa_banco"], "mean"))
                      .round(2).reset_index())
            fig = px.bar(res.melt(id_vars=[COL["segmento"], "productos"],
                                  value_vars=["cliente_min", "cliente_prom", "banco_prom"],
                                  var_name="métrica", value_name="tasa (%)"),
                         x=COL["segmento"], y="tasa (%)", color="métrica", barmode="group",
                         hover_data=["productos"])
            st.plotly_chart(fig, use_container_width=True)
            st.dataframe(res, use_container_width=True, hide_index=True)
        with t3:
            fig = px.scatter(sub.assign(opcion=etiqueta(sub)), x=COL["tasa_banco"], y=COL["tasa_cliente"],
                             color=COL["segmento"], symbol=COL["recurso"], hover_name="opcion")
            st.caption("Abajo = tasa más baja para el cliente.")
            st.plotly_chart(fig, use_container_width=True)
        with t4:
            fig = px.sunburst(sub, path=[COL["segmento"], COL["inversion"], COL["recurso"]],
                              color=COL["tasa_cliente"], color_continuous_scale="RdYlGn_r")
            st.plotly_chart(fig, use_container_width=True)
        with t5:
            st.dataframe(sub.sort_values(COL["tasa_cliente"]), use_container_width=True, hide_index=True)
            botones_exportar(sub, "paso2")

    x, y = st.columns(2)
    x.button("⬅ Volver a la calculadora", on_click=go, args=(1,))
    if y.button("Ver resumen ➡", type="primary", disabled=(n == 0)):
        S.sel = sub
        S.n_grupo = n_grupo
        go(3)
        st.rerun()

# ======================================================================
# STEP 3: summary
# ======================================================================
else:
    st.subheader("✅ 3. Resumen de tu ruta")
    st.write(f"**Clasificación:** {S.grupo}")
    mostrar_conteo(len(S.sel), S.get("n_grupo", len(S.sel)))
    st.dataframe(S.sel.sort_values(COL["tasa_cliente"]), use_container_width=True, hide_index=True)
    botones_exportar(S.sel, "paso3")
    st.button("⬅ Volver", on_click=go, args=(2,))
