import time
import streamlit as st

# ==========================================
# CONFIGURACIÓN DE LA APLICACIÓN
# ==========================================

st.set_page_config(
    page_title="Ruleta de Intercambio",
    page_icon="🎁",
    layout="centered"
)

# ==========================================
# ESTILO VISUAL
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #10172a,
        #22264a
    );
}

h1 {
    color: white !important;
    text-align: center;
}

p {
    color: white;
}

div.stButton > button {
    background-color: #8e24aa;
    color: white;
    border-radius: 12px;
    font-size: 22px;
    font-weight: bold;
    height: 65px;
    width: 100%;
}

div.stButton > button:hover {
    background-color: #ab47bc;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# TÍTULO
# ==========================================

st.title("🎁 RULETA DE INTERCAMBIO 2026")

st.markdown(
    "<h3 style='text-align:center;color:white;'>"
    "Descubre a quién te corresponde regalar"
    "</h3>",
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# PARTICIPANTES DE PRUEBA
# ==========================================

# Son datos ficticios.
# Posteriormente utilizaremos una base de datos.

asignaciones = {
    "demo01": "Participante Demo B",
    "demo02": "Participante Demo C",
    "demo03": "Participante Demo A",
}

# ==========================================
# ENTRADA DE USUARIO
# ==========================================

usuario = st.text_input(
    "Introduce tu usuario de prueba:",
    placeholder="Ejemplo: demo01"
).strip().lower()

# ==========================================
# ESTADO DE LA APLICACIÓN
# ==========================================

if "resultado" not in st.session_state:
    st.session_state.resultado = None

if "usuario_resultado" not in st.session_state:
    st.session_state.usuario_resultado = None

# ==========================================
# BOTÓN GIRAR
# ==========================================

if st.button("🎡 GIRAR RULETA"):

    if usuario == "":
        st.warning("⚠️ Introduce un usuario.")

    elif usuario not in asignaciones:
        st.error("❌ Usuario no encontrado.")
        st.session_state.resultado = None

    else:

        st.session_state.resultado = None

        # ==================================
        # ANIMACIÓN DE RULETA
        # ==================================

        animacion = st.empty()
        progreso = st.progress(0)

        luces = [
            "🟣 ⚪ ⚪ ⚪",
            "⚪ 🟣 ⚪ ⚪",
            "⚪ ⚪ 🟣 ⚪",
            "⚪ ⚪ ⚪ 🟣"
        ]

        total_pasos = 32

        for i in range(total_pasos):

            animacion.markdown(
                f"""
                <h2 style='text-align:center;color:white;'>
                🎡 GIRANDO...
                </h2>

                <h1 style='text-align:center;'>
                {luces[i % 4]}
                </h1>
                """,
                unsafe_allow_html=True
            )

            progreso.progress(
                int((i + 1) / total_pasos * 100)
            )

            # Desaceleración progresiva
            time.sleep(0.035 + i * 0.004)

        animacion.empty()
        progreso.empty()

        # ==================================
        # RESULTADO
        # ==================================

        st.session_state.resultado = asignaciones[usuario]
        st.session_state.usuario_resultado = usuario

# ==========================================
# MOSTRAR RESULTADO
# ==========================================

if (
    st.session_state.resultado is not None
    and st.session_state.usuario_resultado == usuario
):

    st.success("🎉 ¡LA RULETA HA DECIDIDO!")

    st.markdown(
        f"""
        <div style="
            background:#6a1b9a;
            padding:30px;
            border-radius:20px;
            text-align:center;
            color:white;
            font-size:25px;
            font-weight:bold;
        ">

        🎁 TE CORRESPONDE REGALARLE A:

        <br><br>

        {st.session_state.resultado}

        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

st.caption(
    "Versión de prueba by ajv3tl. "
)