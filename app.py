import os
from datetime import datetime

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

# =====================================================
# CONFIGURACIÓN GENERAL
# =====================================================
load_dotenv()

APP_NAME = "AquaClara"
TAGLINE = "Entiende tu consumo, cuida el agua"
LOGO_PATH = "assets/logo_aquaclara.jpeg"
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
API_KEY = os.getenv("OPENAI_API_KEY", "")

client = OpenAI(api_key=API_KEY) if API_KEY and "pega_tu_api_key" not in API_KEY else None

st.set_page_config(
    page_title="AquaClara | Consumo hídrico inteligente",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =====================================================
# ESTILOS VISUALES
# =====================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {
        --deep: #062C43;
        --blue: #0B3C5D;
        --aqua: #00A6A6;
        --sky: #4FC3F7;
        --soft: #F5FAFC;
        --card: #FFFFFF;
        --muted: #5F7080;
        --line: #DDEBF1;
        --green: #20B486;
        --yellow: #F2C94C;
        --orange: #F2994A;
        --red: #EB5757;
    }

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

    .stApp {
        background: radial-gradient(circle at top left, rgba(79,195,247,0.20), transparent 26%),
                    linear-gradient(180deg, #F5FAFC 0%, #EEF7FA 100%);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #FFFFFF 0%, #EAF7FA 100%);
        border-right: 1px solid rgba(0, 166, 166, 0.18);
    }

    .hero {
        padding: 34px 36px;
        border-radius: 28px;
        background: linear-gradient(135deg, rgba(6,44,67,0.96), rgba(0,166,166,0.88)),
                    radial-gradient(circle at right, rgba(79,195,247,0.45), transparent 35%);
        color: white;
        box-shadow: 0 18px 45px rgba(6, 44, 67, 0.22);
        margin-bottom: 22px;
    }

    .hero h1 { color: white; font-size: 48px; letter-spacing: -1.5px; margin-bottom: 4px; }
    .hero p { color: rgba(255,255,255,0.88); font-size: 18px; max-width: 820px; line-height: 1.6; }

    .pill {
        display: inline-block;
        padding: 7px 12px;
        border-radius: 999px;
        background: rgba(255,255,255,0.16);
        border: 1px solid rgba(255,255,255,0.22);
        color: white;
        font-size: 13px;
        font-weight: 700;
        margin-bottom: 12px;
    }

    .card {
        background: rgba(255,255,255,0.94);
        border: 1px solid rgba(221,235,241,0.92);
        border-radius: 22px;
        padding: 22px;
        box-shadow: 0 10px 28px rgba(6, 44, 67, 0.08);
        margin-bottom: 18px;
    }

    .card h3, .card h4 { color: #062C43; margin-top: 0px; }
    .muted { color: #5F7080; line-height: 1.55; }

    .metric-card {
        background: white;
        border-radius: 20px;
        padding: 20px;
        border: 1px solid #DDEBF1;
        box-shadow: 0 10px 25px rgba(6, 44, 67, 0.07);
        min-height: 132px;
        margin-bottom: 16px;
    }

    .metric-title {
        color: #5F7080;
        font-size: 13px;
        text-transform: uppercase;
        letter-spacing: .08em;
        font-weight: 800;
        margin-bottom: 7px;
    }

    .metric-value { color: #062C43; font-size: 30px; font-weight: 800; letter-spacing: -0.5px; }
    .metric-caption { color: #5F7080; font-size: 13px; margin-top: 5px; }

    .status-efficient { border-left: 8px solid #20B486; }
    .status-moderate { border-left: 8px solid #F2C94C; }
    .status-high { border-left: 8px solid #F2994A; }
    .status-veryhigh { border-left: 8px solid #EB5757; }
    .source-strong { border-left: 8px solid #20B486; }
    .source-medium { border-left: 8px solid #F2C94C; }
    .source-weak { border-left: 8px solid #EB5757; }

    .recommendation {
        padding: 14px 16px;
        background: #F7FCFD;
        border: 1px solid #DDEBF1;
        border-radius: 14px;
        margin-bottom: 10px;
        color: #062C43;
    }

    .source-box {
        background: #FFFFFF;
        border-radius: 18px;
        border: 1px solid #DDEBF1;
        padding: 18px;
        margin-bottom: 14px;
    }

    .chat-hint {
        background: #FFFFFF;
        border: 1px dashed rgba(0,166,166,0.48);
        border-radius: 18px;
        padding: 16px 18px;
        color: #062C43;
        margin-bottom: 16px;
    }

    .habit-box {
        background: linear-gradient(180deg, #FFFFFF, #F8FCFD);
        border: 1px solid rgba(0,166,166,0.20);
        border-radius: 22px;
        padding: 18px;
        margin-bottom: 18px;
        box-shadow: 0 8px 22px rgba(6, 44, 67, 0.06);
    }

    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #DDEBF1;
        padding: 16px;
        border-radius: 18px;
        box-shadow: 0 10px 25px rgba(6, 44, 67, 0.06);
    }

    .stButton>button {
        border-radius: 14px;
        border: 1px solid rgba(0,166,166,0.25);
        background: linear-gradient(135deg, #00A6A6, #0B7D96);
        color: white;
        font-weight: 700;
        min-height: 42px;
        box-shadow: 0 8px 18px rgba(0,166,166,0.18);
    }

    .stButton>button:hover {
        border: 1px solid rgba(6,44,67,0.25);
        background: linear-gradient(135deg, #0B3C5D, #00A6A6);
        color: white;
    }

    .footer-note { font-size: 12px; color: #6C7A86; padding-top: 8px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# =====================================================
# FUNCIONES DE NEGOCIO
# =====================================================
@st.cache_data
def cargar_base_conocimiento() -> str:
    try:
        with open("knowledge_base.txt", "r", encoding="utf-8") as archivo:
            return archivo.read()
    except FileNotFoundError:
        return "No se encontró el archivo knowledge_base.txt."


def opciones_origen_m3(tipo_vivienda: str) -> list[str]:
    tipo = tipo_vivienda.lower()
    if "departamento" in tipo or "condominio" in tipo or "residencia" in tipo:
        return [
            "Boleta individual de agua del departamento",
            "Gastos comunes / liquidación de administración",
            "Remarcador individual del edificio",
            "Prorrateo del edificio sin remarcador individual",
            "Estimación propia",
            "No lo sé todavía",
        ]
    if "casa" in tipo:
        return [
            "Boleta individual de agua de la casa",
            "Lectura directa del medidor",
            "Estimación propia",
            "No lo sé todavía",
        ]
    return [
        "Boleta individual de agua",
        "Gastos comunes / administración",
        "Remarcador individual",
        "Estimación propia",
        "No lo sé todavía",
    ]


def evaluar_confiabilidad_origen(origen: str) -> dict:
    texto = origen.lower()
    if "boleta individual" in texto or "remarcador individual" in texto or "lectura directa" in texto:
        return {
            "nivel": "Alta",
            "css": "source-strong",
            "color": "#20B486",
            "mensaje": "Dato adecuado para el MVP: proviene de boleta, medidor o remarcador individual.",
        }
    if "gastos comunes" in texto or "administración" in texto or "administracion" in texto:
        return {
            "nivel": "Media",
            "css": "source-medium",
            "color": "#F2C94C",
            "mensaje": "Dato usable, pero conviene verificar si corresponde a consumo real del departamento o a reparto interno.",
        }
    return {
        "nivel": "Baja",
        "css": "source-weak",
        "color": "#EB5757",
        "mensaje": "Dato referencial. Para mejorar el diagnóstico, busca la boleta, remarcador o detalle de gastos comunes.",
    }


def clasificar_consumo(consumo_total: float, personas: int) -> dict:
    if personas <= 0:
        return {
            "categoria": "invalido",
            "etiqueta": "Dato inválido",
            "consumo_persona": 0,
            "color": "#5F7080",
            "css": "",
            "mensaje": "Ingresa un número válido de personas.",
        }

    consumo_persona = consumo_total / personas

    if consumo_persona <= 4:
        categoria = "eficiente"
        etiqueta = "Eficiente"
        color = "#20B486"
        css = "status-efficient"
        mensaje = "Tu consumo está dentro de un rango eficiente. Conviene mantener hábitos y monitorear cambios mensuales."
    elif consumo_persona <= 6:
        categoria = "moderado"
        etiqueta = "Moderado"
        color = "#F2C94C"
        css = "status-moderate"
        mensaje = "Tu consumo es razonable, pero aún existen oportunidades simples de ahorro."
    elif consumo_persona <= 8:
        categoria = "alto"
        etiqueta = "Alto"
        color = "#F2994A"
        css = "status-high"
        mensaje = "Tu consumo es alto. Revisa hábitos de mayor impacto y posibles fugas."
    else:
        categoria = "muy_alto"
        etiqueta = "Muy alto"
        color = "#EB5757"
        css = "status-veryhigh"
        mensaje = "Tu consumo es muy alto. Prioriza una revisión de fugas y artefactos sanitarios."

    return {
        "categoria": categoria,
        "etiqueta": etiqueta,
        "consumo_persona": consumo_persona,
        "color": color,
        "css": css,
        "mensaje": mensaje,
    }


def evaluar_habitos(ducha_min: float, lavadora_mes: int, loza: str, personas: int) -> dict:
    if ducha_min <= 5:
        ducha_estado = "Eficiente"
        ducha_riesgo = 0
        ducha_msg = "Las duchas están dentro de una meta eficiente. Mantener medición."
    elif ducha_min <= 8:
        ducha_estado = "Moderado"
        ducha_riesgo = 1
        ducha_msg = "Las duchas son aceptables, pero se puede fijar una meta de 5 a 7 minutos."
    elif ducha_min <= 12:
        ducha_estado = "Alto"
        ducha_riesgo = 2
        ducha_msg = "Las duchas son un foco relevante de ahorro. Reducir 2 a 4 minutos por persona."
    else:
        ducha_estado = "Muy alto"
        ducha_riesgo = 3
        ducha_msg = "Las duchas son un foco crítico. Priorizar reducción progresiva y visible."

    lavados_por_persona = lavadora_mes / max(personas, 1)
    if lavados_por_persona <= 3:
        lavadora_estado = "Eficiente/normal"
        lavadora_riesgo = 0
        lavadora_msg = "La frecuencia de lavadora parece razonable si se usa con carga completa."
    elif lavados_por_persona <= 5:
        lavadora_estado = "Moderado"
        lavadora_riesgo = 1
        lavadora_msg = "Hay oportunidad de agrupar cargas y evitar lavados pequeños."
    elif lavados_por_persona <= 7:
        lavadora_estado = "Alto"
        lavadora_riesgo = 2
        lavadora_msg = "La lavadora puede estar aportando al consumo. Agrupar ropa y reducir ciclos."
    else:
        lavadora_estado = "Muy alto"
        lavadora_riesgo = 3
        lavadora_msg = "La frecuencia de lavadora es crítica para el tamaño del hogar. Revisar hábitos de lavado."

    loza_lower = loza.lower()
    if "corriendo" in loza_lower:
        loza_estado = "Alto"
        loza_riesgo = 2
        loza_msg = "Lavar con agua corriendo aumenta el consumo. Cerrar mientras se enjabona es una acción inmediata."
    elif "cortando" in loza_lower or "cerrando" in loza_lower:
        loza_estado = "Eficiente"
        loza_riesgo = 0
        loza_msg = "El hábito de abrir y cortar agua es adecuado. Mantenerlo."
    elif "lavavajillas" in loza_lower:
        loza_estado = "Depende"
        loza_riesgo = 1
        loza_msg = "El lavavajillas puede ser eficiente si se usa con carga completa y modo eco."
    else:
        loza_estado = "Mixto"
        loza_riesgo = 1
        loza_msg = "Conviene estandarizar el método: enjabonar con llave cerrada y enjuagar al final."

    puntaje = ducha_riesgo + lavadora_riesgo + loza_riesgo
    if puntaje <= 1:
        nivel = "Bajo"
        resumen = "Los hábitos reportados no muestran un foco crítico, aunque conviene mantener monitoreo."
    elif puntaje <= 3:
        nivel = "Medio"
        resumen = "Hay oportunidades concretas de ahorro, especialmente si se sostienen por 30 días."
    else:
        nivel = "Alto"
        resumen = "Los hábitos reportados probablemente explican parte del consumo y deben priorizarse en el plan."

    acciones = []
    if ducha_riesgo >= 2:
        acciones.append("Reducir duchas gradualmente hasta una meta de 5 a 7 minutos por persona.")
    if lavadora_riesgo >= 1:
        acciones.append("Usar lavadora solo con carga completa y agrupar ropa para bajar ciclos mensuales.")
    if loza_riesgo >= 1:
        acciones.append("Lavar loza cerrando el agua mientras se enjabona y abrir solo para enjuagar.")
    if not acciones:
        acciones.append("Mantener hábitos actuales y usar la boleta/gastos comunes para monitorear variaciones.")

    return {
        "ducha_min": ducha_min,
        "ducha_estado": ducha_estado,
        "ducha_msg": ducha_msg,
        "lavadora_mes": lavadora_mes,
        "lavados_por_persona": lavados_por_persona,
        "lavadora_estado": lavadora_estado,
        "lavadora_msg": lavadora_msg,
        "loza": loza,
        "loza_estado": loza_estado,
        "loza_msg": loza_msg,
        "nivel_habitos": nivel,
        "resumen": resumen,
        "acciones": acciones,
        "puntaje": puntaje,
        "fecha": datetime.now().strftime("%d-%m-%Y %H:%M"),
    }


def recomendaciones_por_categoria(categoria: str, origen_info: dict | None = None) -> list[str]:
    base = {
        "eficiente": [
            "Mantén el registro mensual de consumo para detectar aumentos inusuales.",
            "Revisa llaves y WC una vez al mes para prevenir fugas pequeñas.",
            "Comparte hábitos eficientes con el resto del hogar para mantener el resultado.",
        ],
        "moderado": [
            "Reduce la ducha diaria en 2 a 3 minutos por persona.",
            "Usa la lavadora solo con carga completa.",
            "Cierra la llave al lavar loza o cepillarte los dientes.",
            "Instala aireadores en grifos de mayor uso.",
        ],
        "alto": [
            "Revisa si el WC pierde agua de forma continua durante el día o la noche.",
            "Identifica quiénes y cuándo usan más agua: ducha, lavado, cocina o riego.",
            "Evita lavar patios, autos o veredas con manguera abierta.",
            "Define una meta de reducción de 10% para el próximo mes.",
        ],
        "muy_alto": [
            "Haz una revisión completa de fugas en WC, llaves, calefón y cañerías visibles.",
            "Compara la cuenta actual con los últimos 3 meses para detectar saltos anormales.",
            "Suspende temporalmente riego o usos exteriores intensivos mientras revisas el origen.",
            "Evalúa apoyo técnico si el consumo no baja después de corregir hábitos.",
        ],
    }
    recomendaciones = base.get(categoria, ["Ingresa datos válidos para generar recomendaciones."])
    if origen_info and origen_info.get("nivel") != "Alta":
        recomendaciones = [
            "Primero valida el origen del dato en m³: boleta, remarcador, gastos comunes o administración.",
        ] + recomendaciones
    return recomendaciones


def crear_plan_personalizado(diagnostico: dict | None, habitos: dict | None) -> pd.DataFrame:
    categoria = diagnostico["categoria"] if diagnostico else "moderado"
    origen_nivel = diagnostico.get("origen_nivel", "Media") if diagnostico else "Media"

    datos = []
    datos.append([
        "Semana 1",
        "Validar dato base",
        "Confirmar que el consumo ingresado corresponde a m³ del hogar/departamento. En edificio, revisar gastos comunes, remarcador o administración.",
        "Alta" if origen_nivel != "Alta" else "Media",
    ])

    if categoria in ["alto", "muy_alto"]:
        datos.append(["Semana 1", "Descartar fugas", "Revisar WC, llaves, ducha, calefón y cañerías visibles. Si el medidor avanza sin uso, priorizar reparación.", "Alta"])
    else:
        datos.append(["Semana 1", "Monitoreo preventivo", "Registrar consumo y comparar con meses anteriores para detectar saltos.", "Media"])

    if habitos:
        if habitos["ducha_estado"] in ["Alto", "Muy alto"]:
            datos.append(["Semana 2", "Duchas con meta", f"Bajar duchas desde {habitos['ducha_min']:.0f} minutos promedio hacia 5 a 7 minutos.", "Alta"])
        else:
            datos.append(["Semana 2", "Mantener ducha eficiente", "Mantener duchas cercanas a 5 a 7 minutos y medir con temporizador.", "Media"])

        if habitos["lavadora_estado"] in ["Moderado", "Alto", "Muy alto"]:
            datos.append(["Semana 3", "Optimizar lavadora", f"Reducir cargas pequeñas. Frecuencia actual: {habitos['lavadora_mes']} lavados/mes.", "Alta"])
        else:
            datos.append(["Semana 3", "Lavadora eficiente", "Mantener uso con carga completa y evitar ciclos innecesarios.", "Baja"])

        if habitos["loza_estado"] in ["Alto", "Depende", "Mixto"]:
            datos.append(["Semana 3", "Cambiar lavado de loza", "Enjabonar con llave cerrada y abrir solo para enjuagar. Convertirlo en regla del hogar.", "Alta"])
        else:
            datos.append(["Semana 3", "Mantener lavado eficiente", "Seguir abriendo y cortando el agua durante el lavado de loza.", "Baja"])
    else:
        datos.append(["Semana 2", "Levantar hábitos", "Responder en el chat: tiempo de ducha, frecuencia de lavadora y forma de lavar loza.", "Alta"])
        datos.append(["Semana 3", "Reducir usos frecuentes", "Aplicar acciones en ducha, lavadora y loza según lo que indique el chat.", "Media"])

    datos.append(["Semana 4", "Comparar resultado", "Revisar boleta/gastos comunes del mes siguiente y comparar m³. Si no baja, profundizar en fugas o medición.", "Media"])

    return pd.DataFrame(datos, columns=["Periodo", "Acción", "Detalle", "Prioridad"])


def crear_gauge(consumo_persona: float, color: str) -> go.Figure:
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=round(consumo_persona, 2),
            number={"suffix": " m³/persona", "font": {"size": 28}},
            gauge={
                "axis": {"range": [0, 12], "tickwidth": 1, "tickcolor": "#5F7080"},
                "bar": {"color": color, "thickness": 0.24},
                "bgcolor": "white",
                "borderwidth": 1,
                "bordercolor": "#DDEBF1",
                "steps": [
                    {"range": [0, 4], "color": "rgba(32,180,134,0.18)"},
                    {"range": [4, 6], "color": "rgba(242,201,76,0.22)"},
                    {"range": [6, 8], "color": "rgba(242,153,74,0.22)"},
                    {"range": [8, 12], "color": "rgba(235,87,87,0.20)"},
                ],
                "threshold": {"line": {"color": "#062C43", "width": 3}, "thickness": 0.8, "value": 6},
            },
            title={"text": "Consumo mensual per cápita", "font": {"size": 16, "color": "#062C43"}},
        )
    )
    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=55, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        font={"family": "Inter, Arial", "color": "#062C43"},
    )
    return fig


def diagnostico_to_text(diagnostico: dict | None) -> str:
    if not diagnostico:
        return "No hay diagnóstico cargado todavía."
    return (
        f"Personas: {diagnostico['personas']}\n"
        f"Consumo mensual total: {diagnostico['consumo_total']:.2f} m³\n"
        f"Consumo por persona: {diagnostico['consumo_persona']:.2f} m³/persona/mes\n"
        f"Clasificación: {diagnostico['etiqueta']}\n"
        f"Tipo de vivienda: {diagnostico['tipo_vivienda']}\n"
        f"Comuna/ciudad: {diagnostico['ciudad']}\n"
        f"Origen del dato m³: {diagnostico['origen_m3']}\n"
        f"Confiabilidad del dato: {diagnostico['origen_nivel']}\n"
        f"Observación: {diagnostico.get('observacion', 'Sin observación')}"
    )


def habitos_to_text(habitos: dict | None) -> str:
    if not habitos:
        return "No hay hábitos cargados todavía."
    return (
        f"Ducha promedio: {habitos['ducha_min']:.0f} minutos ({habitos['ducha_estado']})\n"
        f"Lavadora: {habitos['lavadora_mes']} lavados/mes ({habitos['lavadora_estado']})\n"
        f"Lavados por persona al mes: {habitos['lavados_por_persona']:.1f}\n"
        f"Forma de lavar loza: {habitos['loza']} ({habitos['loza_estado']})\n"
        f"Nivel de hábitos: {habitos['nivel_habitos']}\n"
        f"Resumen: {habitos['resumen']}"
    )


def demo_reply(pregunta: str, diagnostico: dict | None, habitos: dict | None, base_conocimiento: str) -> str:
    pregunta_lower = pregunta.lower()
    contexto = ""
    if diagnostico:
        contexto += (
            f"Según el último diagnóstico, el hogar tiene {diagnostico['personas']} personas, "
            f"consume {diagnostico['consumo_total']:.1f} m³ al mes y equivale a "
            f"{diagnostico['consumo_persona']:.2f} m³ por persona al mes. "
            f"La categoría es {diagnostico['etiqueta'].lower()}. "
            f"El dato viene de: {diagnostico['origen_m3']} ({diagnostico['origen_nivel']}).\n\n"
        )
    if habitos:
        contexto += (
            f"Hábitos reportados: duchas de {habitos['ducha_min']:.0f} min, "
            f"{habitos['lavadora_mes']} lavados de ropa al mes y loza: {habitos['loza'].lower()}.\n\n"
        )

    if any(p in pregunta_lower for p in ["ducha", "duchas"]):
        if habitos:
            return contexto + f"Sobre las duchas: {habitos['ducha_msg']} Siguiente paso: definan una meta visible y midan durante una semana."
        return "Para analizar duchas necesito saber cuántos minutos dura en promedio una ducha por persona. En el chat puedes completar la sección de hábitos."

    if any(p in pregunta_lower for p in ["lavadora", "ropa", "lavar la ropa"]):
        if habitos:
            return contexto + f"Sobre la lavadora: {habitos['lavadora_msg']} Siguiente paso: agrupen cargas y eviten lavados pequeños durante 30 días."
        return "Para analizar el uso de lavadora necesito saber cuántas veces lavan ropa al mes y cuántas personas viven en el hogar."

    if any(p in pregunta_lower for p in ["loza", "platos", "agua corriendo", "lavaplatos"]):
        if habitos:
            return contexto + f"Sobre la loza: {habitos['loza_msg']} Siguiente paso: transformar esa práctica en regla familiar durante una semana."
        return "Para analizar el lavado de loza necesito saber si lavan con agua corriendo, abriendo y cortando el agua, con lavavajillas o de forma mixta."

    if any(p in pregunta_lower for p in ["fuga", "wc", "filtración", "filtracion"]):
        return contexto + "Para detectar una posible fuga, parte por el WC, llaves y cañerías visibles. Un indicio útil es que el medidor siga avanzando cuando nadie está usando agua. Si el consumo subió de golpe, revisa fugas antes de culpar solo a los hábitos."

    if any(p in pregunta_lower for p in ["ahorrar", "reducir", "bajar", "mejorar", "plan"]):
        acciones = []
        if habitos:
            acciones = habitos["acciones"]
        else:
            acciones = ["reducir duchas", "usar lavadora con carga completa", "cerrar agua al lavar loza"]
        return contexto + "Plan recomendado: " + " ".join([f"{i+1}) {a}" for i, a in enumerate(acciones)]) + " Luego comparen el próximo consumo en m³."

    if any(p in pregunta_lower for p in ["normal", "alto", "consumo", "m3", "m³"]):
        if diagnostico:
            return contexto + f"El consumo se clasifica como {diagnostico['etiqueta'].lower()}. Se calcula dividiendo m³ mensuales por número de personas. Como siguiente paso, conviene revisar hábitos de ducha, lavadora y loza para explicar el resultado."
        return "Para decir si el consumo es normal necesito número de personas, tipo de vivienda, comuna, origen del dato en m³ y consumo mensual. Empieza en Inicio y luego Diagnóstico."

    return contexto + "Puedo ayudarte con consumo hídrico residencial, origen del dato en m³, duchas, lavadora, lavado de loza, fugas y plan de ahorro. Para más precisión, completa Inicio, Diagnóstico y Hábitos en el chat."


def generar_respuesta_ia(pregunta: str, diagnostico: dict | None, habitos: dict | None, historial: list[dict], base_conocimiento: str) -> str:
    if not client:
        return demo_reply(pregunta, diagnostico, habitos, base_conocimiento)

    instrucciones = f"""
    Eres AquaClara, un asistente inteligente especializado en consumo hídrico residencial.

    Identidad:
    - Nombre: AquaClara.
    - Propósito: transformar datos de consumo de agua del hogar en orientación clara y acciones concretas.
    - Usuario: jefe/a de hogar no experto, especialmente útil para un caso piloto en Quilicura, aunque la comuna puede editarse.

    Reglas de respuesta:
    1. Responde en español claro, cercano y profesional.
    2. Mantén respuestas breves: máximo 2 a 4 párrafos, salvo que el usuario pida más detalle.
    3. Usa el diagnóstico y los hábitos cuando existan.
    4. No inventes datos oficiales. Si algo es referencial, dilo.
    5. Si falta información, pide datos simples: personas, consumo mensual en m³, origen del dato, tiempo de ducha, lavadora y forma de lavar loza.
    6. Si la pregunta está fuera del consumo hídrico residencial, redirígela amablemente.
    7. Entrega siempre un siguiente paso práctico.
    8. Si el dato proviene de prorrateo, estimación o el usuario no sabe su origen, advierte que el diagnóstico es más referencial.

    Diagnóstico del usuario:
    {diagnostico_to_text(diagnostico)}

    Hábitos del usuario:
    {habitos_to_text(habitos)}

    Base de conocimiento:
    {base_conocimiento}
    """

    input_items = []
    for mensaje in historial[-8:]:
        input_items.append({"role": mensaje["role"], "content": mensaje["content"]})
    input_items.append({"role": "user", "content": pregunta})

    try:
        respuesta = client.responses.create(
            model=MODEL,
            instructions=instrucciones,
            input=input_items,
        )
        return respuesta.output_text
    except Exception as error:
        return (
            "No pude conectar con la API en este momento. "
            "Dejo una respuesta en modo demo:\n\n"
            + demo_reply(pregunta, diagnostico, habitos, base_conocimiento)
            + f"\n\nDetalle técnico: {str(error)[:180]}"
        )


def reset_chat():
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hola, soy AquaClara 💧. Puedo ayudarte a entender tu consumo de agua, detectar posibles excesos y definir acciones simples de ahorro.",
        }
    ]


# =====================================================
# ESTADO INICIAL
# =====================================================
base_conocimiento = cargar_base_conocimiento()

if "messages" not in st.session_state:
    reset_chat()

if "datos_hogar" not in st.session_state:
    st.session_state.datos_hogar = {
        "personas": 4,
        "tipo_vivienda": "Departamento",
        "ciudad": "Quilicura",
        "caso_piloto_quilicura": True,
        "origen_m3": "Gastos comunes / liquidación de administración",
        "origen_nivel": "Media",
        "origen_mensaje": "Dato usable, pero conviene verificar si corresponde a consumo real del departamento o a reparto interno.",
    }

if "diagnostico" not in st.session_state:
    st.session_state.diagnostico = None

if "habitos" not in st.session_state:
    st.session_state.habitos = None

# =====================================================
# SIDEBAR
# =====================================================
with st.sidebar:
    if os.path.exists(LOGO_PATH):
        st.image(LOGO_PATH, use_container_width=True)
    else:
        st.markdown("# 💧 AquaClara")

    st.markdown("### AquaClara")
    st.markdown("**Asistente para consumo hídrico residencial.**")
    st.markdown("---")

    pagina = st.radio(
        "Navegación",
        ["Inicio", "Diagnóstico", "Chat AquaClara", "Plan de ahorro", "Fuentes"],
        label_visibility="collapsed",
    )

    st.markdown("---")
    modo = "IA conectada" if client else "Modo demo sin API"
    st.caption(f"Estado: {modo}")
    st.caption(f"Modelo: {MODEL if client else 'demo local'}")

    if st.button("Limpiar chat"):
        reset_chat()
        st.rerun()

# =====================================================
# PÁGINA: INICIO
# =====================================================
if pagina == "Inicio":
    st.markdown(
        f"""
        <div class="hero">
            <div class="pill">MVP funcional · IA aplicada · consumo hídrico residencial</div>
            <h1>{APP_NAME}</h1>
            <p><strong>{TAGLINE}.</strong> AquaClara convierte una cuenta de agua difícil de interpretar en un diagnóstico simple, recomendaciones personalizadas y conversación guiada.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            """
            <div class="metric-card">
                <div class="metric-title">Problema</div>
                <div class="metric-value">Dato poco claro</div>
                <div class="metric-caption">El usuario ve m³ o cobros, pero no sabe si su consumo es alto ni qué hábito corregir.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            """
            <div class="metric-card">
                <div class="metric-title">Solución</div>
                <div class="metric-value">Diagnóstico + chat</div>
                <div class="metric-caption">Primero levanta datos del hogar; luego analiza consumo, hábitos y plan de acción.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            """
            <div class="metric-card">
                <div class="metric-title">Caso piloto</div>
                <div class="metric-value">Quilicura</div>
                <div class="metric-caption">Se deja como ubicación por defecto para el pitch, pero puede editarse.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    left, right = st.columns([1.08, 1])
    with left:
        st.markdown("### Paso 1 · Datos iniciales del hogar")
        datos_actuales = st.session_state.datos_hogar
        with st.form("form_inicio"):
            personas = st.number_input("Número de personas en el hogar", min_value=1, max_value=15, value=int(datos_actuales.get("personas", 4)), step=1)
            tipo_vivienda = st.selectbox(
                "Tipo de vivienda",
                ["Departamento", "Casa", "Condominio", "Pieza/Residencia", "Otro"],
                index=["Departamento", "Casa", "Condominio", "Pieza/Residencia", "Otro"].index(datos_actuales.get("tipo_vivienda", "Departamento")) if datos_actuales.get("tipo_vivienda", "Departamento") in ["Departamento", "Casa", "Condominio", "Pieza/Residencia", "Otro"] else 0,
            )
            caso_piloto = st.checkbox("Usar Quilicura como ubicación del caso piloto", value=bool(datos_actuales.get("caso_piloto_quilicura", True)))
            ciudad = st.text_input("Comuna / ubicación", value="Quilicura" if caso_piloto else datos_actuales.get("ciudad", "Quilicura"), disabled=caso_piloto)

            opciones = opciones_origen_m3(tipo_vivienda)
            origen_default = datos_actuales.get("origen_m3", opciones[0])
            origen_index = opciones.index(origen_default) if origen_default in opciones else 0
            origen_m3 = st.selectbox("¿De dónde obtendrás el consumo mensual en m³?", opciones, index=origen_index)
            guardar = st.form_submit_button("Guardar datos iniciales")

        if guardar:
            origen_info = evaluar_confiabilidad_origen(origen_m3)
            st.session_state.datos_hogar = {
                "personas": personas,
                "tipo_vivienda": tipo_vivienda,
                "ciudad": "Quilicura" if caso_piloto else ciudad,
                "caso_piloto_quilicura": caso_piloto,
                "origen_m3": origen_m3,
                "origen_nivel": origen_info["nivel"],
                "origen_mensaje": origen_info["mensaje"],
                "origen_css": origen_info["css"],
                "origen_color": origen_info["color"],
            }
            st.success("Datos iniciales guardados. Sigue a Diagnóstico para ingresar el consumo mensual en m³.")
            st.rerun()

    with right:
        datos = st.session_state.datos_hogar
        origen_info = evaluar_confiabilidad_origen(datos["origen_m3"])
        st.markdown(
            f"""
            <div class="card {origen_info['css']}">
                <h3>Datos actuales para el pitch</h3>
                <p class="muted"><strong>Personas:</strong> {datos['personas']}</p>
                <p class="muted"><strong>Vivienda:</strong> {datos['tipo_vivienda']}</p>
                <p class="muted"><strong>Ubicación:</strong> {datos['ciudad']}</p>
                <p class="muted"><strong>Origen m³:</strong> {datos['origen_m3']}</p>
                <p class="muted"><strong>Confiabilidad:</strong> {origen_info['nivel']}. {origen_info['mensaje']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="card">
                <h3>Secuencia recomendada</h3>
                <p class="muted"><strong>Inicio:</strong> perfil del hogar y origen del dato → <strong>Diagnóstico:</strong> consumo mensual en m³ → <strong>Chat:</strong> preguntas rápidas de ducha, lavadora y loza → <strong>Plan:</strong> acciones personalizadas.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# =====================================================
# PÁGINA: DIAGNÓSTICO
# =====================================================
elif pagina == "Diagnóstico":
    st.markdown("# Diagnóstico de consumo 💧")
    st.markdown("Ingresa el consumo mensual en m³ y AquaClara lo interpreta según los datos iniciales del hogar.")

    datos = st.session_state.datos_hogar
    origen_info = evaluar_confiabilidad_origen(datos["origen_m3"])

    st.markdown(
        f"""
        <div class="card {origen_info['css']}">
            <h3>Origen del dato en m³</h3>
            <p class="muted"><strong>Vivienda:</strong> {datos['tipo_vivienda']} · <strong>Origen seleccionado:</strong> {datos['origen_m3']} · <strong>Confiabilidad:</strong> {origen_info['nivel']}</p>
            <p class="muted">{origen_info['mensaje']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_form, col_result = st.columns([1, 1.25])

    with col_form:
        st.markdown("### Paso 2 · Consumo mensual")
        with st.form("form_diagnostico"):
            personas = st.number_input("Número de personas", min_value=1, max_value=15, value=int(datos["personas"]), step=1)
            consumo_total = st.number_input("Consumo mensual total (m³)", min_value=0.0, max_value=300.0, value=28.0, step=0.5)
            observacion = st.text_area("Observación opcional", placeholder="Ej.: subió la cuenta, usamos lavadora todos los días, posible fuga, dato viene de gastos comunes...")
            submitted = st.form_submit_button("Analizar consumo")

        st.caption("Tip para la demo: usa 4 personas y 28 m³/mes. El resultado queda claro para explicar el problema.")

        if submitted:
            resultado = clasificar_consumo(consumo_total, personas)
            st.session_state.diagnostico = {
                **resultado,
                "personas": personas,
                "consumo_total": consumo_total,
                "tipo_vivienda": datos["tipo_vivienda"],
                "ciudad": datos["ciudad"],
                "origen_m3": datos["origen_m3"],
                "origen_nivel": origen_info["nivel"],
                "origen_mensaje": origen_info["mensaje"],
                "observacion": observacion,
                "fecha": datetime.now().strftime("%d-%m-%Y %H:%M"),
            }
            st.success("Diagnóstico generado. Ahora puedes ir al chat y completar las preguntas rápidas de hábitos.")

    with col_result:
        diagnostico = st.session_state.diagnostico
        if diagnostico:
            st.markdown("### Resultado")
            m1, m2, m3 = st.columns(3)
            m1.metric("Consumo total", f"{diagnostico['consumo_total']:.1f} m³/mes")
            m2.metric("Personas", f"{diagnostico['personas']}")
            m3.metric("Por persona", f"{diagnostico['consumo_persona']:.2f} m³")

            st.plotly_chart(crear_gauge(diagnostico["consumo_persona"], diagnostico["color"]), use_container_width=True)

            st.markdown(
                f"""
                <div class="card {diagnostico['css']}">
                    <h3>Clasificación: {diagnostico['etiqueta']}</h3>
                    <p class="muted">{diagnostico['mensaje']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown("### Recomendaciones principales")
            for rec in recomendaciones_por_categoria(diagnostico["categoria"], origen_info):
                st.markdown(f"<div class='recommendation'>💧 {rec}</div>", unsafe_allow_html=True)
        else:
            st.markdown(
                """
                <div class="card">
                    <h3>Aún no hay diagnóstico</h3>
                    <p class="muted">Completa el formulario y presiona <strong>Analizar consumo</strong>. El diagnóstico se alimenta del perfil creado en Inicio.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# =====================================================
# PÁGINA: CHAT
# =====================================================
elif pagina == "Chat AquaClara":
    st.markdown("# Chat AquaClara 🤖💧")

    diagnostico = st.session_state.diagnostico
    habitos = st.session_state.habitos

    if diagnostico:
        st.markdown(
            f"""
            <div class="chat-hint">
            El chat usará tu último diagnóstico: <strong>{diagnostico['consumo_total']:.1f} m³/mes</strong>, <strong>{diagnostico['personas']} personas</strong>, clasificación <strong>{diagnostico['etiqueta']}</strong>, origen del dato <strong>{diagnostico['origen_m3']}</strong>.
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class="chat-hint">
            Todavía no hay diagnóstico cargado. Puedes conversar igual, pero para respuestas personalizadas conviene completar Inicio y Diagnóstico.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### Preguntas rápidas de hábitos")
    st.markdown(
        """
        <div class="habit-box">
        <strong>Objetivo:</strong> que AquaClara no solo mire los m³ de la boleta, sino que conecte el consumo con hábitos concretos: ducha, lavadora y lavado de loza.
        </div>
        """,
        unsafe_allow_html=True,
    )

    prompt_elegido = None
    with st.form("form_habitos"):
        c1, c2, c3 = st.columns(3)
        with c1:
            ducha_min = st.slider("¿Cuánto duran en promedio las duchas?", min_value=3, max_value=30, value=10, step=1, help="Minutos promedio por ducha/persona.")
        with c2:
            lavadora_mes = st.number_input("¿Cuántas veces lavan ropa al mes?", min_value=0, max_value=80, value=12, step=1, help="Frecuencia mensual aproximada de uso de lavadora.")
        with c3:
            loza = st.selectbox(
                "¿Cómo lavan la loza?",
                [
                    "Con agua corriendo la mayor parte del tiempo",
                    "Abriendo y cortando el agua",
                    "Con lavavajillas, normalmente carga completa",
                    "Mixto / depende de la persona",
                ],
            )
        analizar_habitos = st.form_submit_button("Guardar hábitos y analizarlos en el chat")

    if analizar_habitos:
        personas_base = diagnostico["personas"] if diagnostico else st.session_state.datos_hogar["personas"]
        st.session_state.habitos = evaluar_habitos(ducha_min, lavadora_mes, loza, personas_base)
        habitos = st.session_state.habitos
        prompt_elegido = (
            "Analiza mis hábitos de consumo de agua. "
            f"En promedio las duchas duran {ducha_min} minutos, lavamos ropa {lavadora_mes} veces al mes y lavamos la loza así: {loza}. "
            "Dime cuáles son los focos principales y qué plan de acción recomiendas."
        )

    if habitos:
        st.markdown("### Resumen de hábitos cargados")
        h1, h2, h3, h4 = st.columns(4)
        h1.metric("Ducha", f"{habitos['ducha_min']:.0f} min", habitos["ducha_estado"])
        h2.metric("Lavadora", f"{habitos['lavadora_mes']} / mes", habitos["lavadora_estado"])
        h3.metric("Loza", habitos["loza_estado"])
        h4.metric("Riesgo hábitos", habitos["nivel_habitos"])

    st.markdown("#### Botones rápidos para la demo")
    q1, q2, q3, q4 = st.columns(4)
    if q1.button("¿Mi consumo es alto?"):
        prompt_elegido = "¿Mi consumo es alto para mi hogar y qué significa en m³ por persona?"
    if q2.button("Analiza duchas"):
        prompt_elegido = "Analiza el impacto de nuestro tiempo promedio de ducha y dame una meta realista."
    if q3.button("Analiza lavadora y loza"):
        prompt_elegido = "Analiza nuestros hábitos de lavadora y lavado de loza. ¿Qué deberíamos cambiar primero?"
    if q4.button("Plan personalizado"):
        prompt_elegido = "Con mi diagnóstico y hábitos, crea un plan de acción simple para reducir consumo este mes."

    for mensaje in st.session_state.messages:
        with st.chat_message(mensaje["role"]):
            st.markdown(mensaje["content"])

    pregunta_usuario = st.chat_input("Escribe tu pregunta sobre consumo hídrico...")
    pregunta = prompt_elegido or pregunta_usuario

    if pregunta:
        st.session_state.messages.append({"role": "user", "content": pregunta})
        with st.chat_message("user"):
            st.markdown(pregunta)

        with st.chat_message("assistant"):
            with st.spinner("AquaClara está analizando tu consulta..."):
                respuesta = generar_respuesta_ia(
                    pregunta=pregunta,
                    diagnostico=diagnostico,
                    habitos=habitos,
                    historial=st.session_state.messages[:-1],
                    base_conocimiento=base_conocimiento,
                )
            st.markdown(respuesta)

        st.session_state.messages.append({"role": "assistant", "content": respuesta})

# =====================================================
# PÁGINA: PLAN DE AHORRO
# =====================================================
elif pagina == "Plan de ahorro":
    st.markdown("# Plan de ahorro de 30 días 📅")

    diagnostico = st.session_state.diagnostico
    habitos = st.session_state.habitos

    if not diagnostico:
        st.info("Primero genera un diagnóstico para personalizar el plan. Mientras tanto, se muestra un plan general.")
        etiqueta = "General"
    else:
        etiqueta = diagnostico["etiqueta"]

    if not habitos:
        st.warning("Aún no se han respondido las preguntas rápidas de hábitos. El plan será menos preciso. Completa ducha, lavadora y loza en el Chat AquaClara.")

    st.markdown(
        f"""
        <div class="card">
            <h3>Plan sugerido: {etiqueta}</h3>
            <p class="muted">Este plan combina el dato base en m³ con hábitos concretos levantados en el chat. Así se ve como una solución accionable, no solo como una respuesta conversacional.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    df_plan = crear_plan_personalizado(diagnostico, habitos)
    st.dataframe(df_plan, use_container_width=True, hide_index=True)

    st.markdown("### Prioridades detectadas")
    if habitos:
        for accion in habitos["acciones"]:
            st.markdown(f"<div class='recommendation'>✅ {accion}</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div class='recommendation'>✅ Levantar hábitos en el chat para personalizar el plan.</div>", unsafe_allow_html=True)

    st.markdown("### Cómo mostrarlo en el pitch")
    st.markdown(
        """
        <div class="card">
            <p class="muted">
            Después del diagnóstico, muestra que AquaClara pregunta por hábitos específicos y transforma esa información en un plan de acción. Esto ayuda a cumplir con un MVP claro, funcional y conectado a una solución mayor.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# =====================================================
# PÁGINA: FUENTES
# =====================================================
elif pagina == "Fuentes":
    st.markdown("# Fuentes, alcance y metodología")

    st.markdown(
        """
        <div class="source-box">
            <h3>Metodología usada en el MVP</h3>
            <p class="muted">AquaClara usa una clasificación referencial del consumo mensual por persona. El objetivo no es reemplazar una auditoría profesional, sino entregar una primera lectura clara y accionable para el hogar.</p>
        </div>
        <div class="source-box">
            <h3>Obtención del dato en m³</h3>
            <p class="muted">En casas, el consumo mensual puede obtenerse desde boleta individual o lectura del medidor. En departamentos, puede venir desde boleta individual, gastos comunes, remarcador, prorrateo o estimación. Por eso AquaClara pregunta el origen del dato antes de diagnosticar.</p>
        </div>
        <div class="source-box">
            <h3>Clasificación referencial</h3>
            <ul class="muted">
                <li>Hasta 4 m³/persona/mes: eficiente.</li>
                <li>4 a 6 m³/persona/mes: moderado.</li>
                <li>6 a 8 m³/persona/mes: alto.</li>
                <li>Más de 8 m³/persona/mes: muy alto.</li>
            </ul>
        </div>
        <div class="source-box">
            <h3>Uso responsable</h3>
            <p class="muted">El sistema debe comunicar que sus resultados son orientativos. Para problemas graves, fugas persistentes o cobros anómalos, el usuario debe revisar su instalación o contactar a la empresa sanitaria correspondiente.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Ver base de conocimiento cargada"):
        st.text(base_conocimiento)

    st.markdown("<div class='footer-note'>AquaClara MVP · Versión corregida con hábitos, origen del dato m³ y plan personalizado.</div>", unsafe_allow_html=True)
