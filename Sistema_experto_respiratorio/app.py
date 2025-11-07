import streamlit as st
from motor_inferencia import MotorInferencia

st.set_page_config(page_title="Sistema Respiratorio", layout="centered")

st.title("Sistema Experto Respiratorio")

st.write("Responde lo siguiente")

# Inicializar motor
motor = MotorInferencia('base_conocimiento.yml')

# Control de reinicio
if "reset" not in st.session_state:
    st.session_state.reset = False

def reset_form():
    """
    Funcion para reiniciar todas las entradas del formulario.
    """
    st.session_state.reset = True
    for key in list(st.session_state.keys()):
        if key != "reset":
            del st.session_state[key]

# === Datos basicos ===
st.header("Datos del paciente")
edad = st.number_input("Edad (años)", min_value=0, max_value=120, value=30, key="edad")
sexo = st.radio("Sexo", ["Masculino", "Femenino"], key="sexo")

# === Sintomas principales ===
st.header("Sintomas principales")
sibilancias = st.checkbox("Tiene sibilancias (pitos al respirar)?", key="sibilancias")
tos = st.checkbox("Tiene tos?", key="tos")
tos_nocturna = st.checkbox("La tos empeora por la noche?", key="tos_nocturna")
tos_productiva = st.checkbox("La tos produce esputo (flema)?", key="tos_productiva")
disnea_aguda = st.checkbox("Tiene dificultad para respirar?", key="disnea_aguda")
fiebre = st.checkbox("Tiene fiebre?", key="fiebre")
fiebre_alta = st.checkbox("Tiene fiebre alta (> 38.5°C)?", key="fiebre_alta")
crepitantes = st.checkbox("El medico escucho crepitantes al auscultar?", key="crepitantes")

# === Factores de riesgo ===
st.header("Factores de riesgo")
antecedente_tabaquismo = st.checkbox("Tiene antecedente de tabaquismo?", key="antecedente_tabaquismo")
antecedente_alergia = st.checkbox("Tiene antecedentes de alergia o asma?", key="antecedente_alergia")
anosmia = st.checkbox("Ha perdido el olfato (anosmia)?", key="anosmia")

# === Duracion y evolucion ===
st.header("Duracion y evolucion")
tos_cronica = st.checkbox("Tiene tos cronica?", key="tos_cronica")
esputo_cronico = st.checkbox("Produce esputo cronicamente?", key="esputo_cronico")
sintomas_menor_3semanas = st.checkbox("Los sintomas duran menos de 3 semanas?", key="sintomas_menor_3semanas")
consolidacion_rx = st.checkbox("Hay consolidacion en radiografia de torax?", key="consolidacion_rx")

col1, col2 = st.columns(2)

with col1:
    diagnosticar = st.button("Obtener diagnostico")

with col2:
    limpiar = st.button("Limpiar respuestas", on_click=reset_form)

# Diccionario de nombres de diagnostico
nombres_diagnosticos = {
    "bronquitis_aguda": "Bronquitis Aguda",
    "asma": "Asma",
    "neumonia": "Neumonia",
    "covid19": "COVID-19",
    "epoc": "EPOC (Enfermedad Pulmonar Obstructiva Cronica)",
    "resfriado_comun": "Resfriado Comun",
    "sinusitis": "Sinusitis",
    "alergia_respiratoria": "Alergia Respiratoria",
    "gripe": "Gripe (Influenza)"
}

# === Diagnostico ===
if diagnosticar:
    hechos = {
        'sibilancias': sibilancias,
        'tos': tos,
        'tos_nocturna': tos_nocturna,
        'tos_productiva': tos_productiva,
        'disnea_aguda': disnea_aguda,
        'fiebre': fiebre,
        'fiebre_alta': fiebre_alta,
        'crepitantes': crepitantes,
        'antecedente_tabaquismo': antecedente_tabaquismo,
        'antecedente_alergia': antecedente_alergia,
        'anosmia': anosmia,
        'tos_cronica': tos_cronica,
        'esputo_cronico': esputo_cronico,
        'sintomas_menor_3semanas': sintomas_menor_3semanas,
        'consolidacion_rx': consolidacion_rx
    }

    resultados, _ = motor.encadenamiento_adelante(hechos)

    if resultados:
        diag, cf = max(resultados.items(), key=lambda x: x[1])
        nombre_legible = nombres_diagnosticos.get(diag, diag.replace("_", " ").capitalize())
        st.success(f"**Diagnostico sugerido:** {nombre_legible}")
        st.info(f"**Certeza estimada:** {round(cf*100,1)}%")
    else:
        st.warning("No se encontro un diagnostico con las reglas actuales. Intenta marcar mas sintomas relacionados.")

# Reinicia formulario
if st.session_state.reset:
    st.session_state.reset = False
    st.rerun()
