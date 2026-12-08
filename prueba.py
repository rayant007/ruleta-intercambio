from pathlib import Path
from html import escape

import streamlit as st

import config as cfg

from estilos import aplicar_estilos
from animaciones import mostrar_nieve, mostrar_santa
from participantes import obtener_asignacion
from ruleta import girar_ruleta, mostrar_resultado


# ==========================================
# CONFIGURACIÓN DE LA APLICACIÓN
# ==========================================

st.set_page_config(
    page_title=cfg.TITULO_PAGINA,
    page_icon=cfg.ICONO_PAGINA,
    layout="centered"
)


# ==========================================
# APLICAR ESTILOS
# ==========================================

aplicar_estilos()


# ==========================================
# MOSTRAR NIEVE
# ==========================================

mostrar_nieve()


# ==========================================
# BANNER NAVIDEÑO
# ==========================================

# Nombre de la imagen definido en config.py
#
# Ejemplo:
# NOMBRE_BANNER = "banner_navidad.png"

banner = Path(__file__).with_name(
    cfg.NOMBRE_BANNER
)


# ==========================================
# MOSTRAR BANNER O TÍTULO ORIGINAL
# ==========================================

if banner.exists():

    # Si existe el banner, mostrarlo.
    # No mostrar el título original para
    # evitar que aparezca duplicado.

    st.image(
        str(banner),
        use_container_width=True
    )

else:

    # Si no existe el banner,
    # conservar el título original.

    st.markdown(
        f'<h1 class="titulo-navidad">'
        f'{escape(cfg.TEXTO_TITULO)}'
        f'</h1>',
        unsafe_allow_html=True
    )


# ==========================================
# SUBTÍTULO
# ==========================================

# El subtítulo siempre se muestra,
# independientemente de si existe el banner.

st.markdown(
    f'<h3 class="subtitulo-navidad">'
    f'{escape(cfg.TEXTO_SUBTITULO)}'
    f'</h3>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# ENTRADA DE USUARIO
# ==========================================

usuario = st.text_input(
    cfg.TEXTO_ETIQUETA_USUARIO,
    placeholder=cfg.TEXTO_EJEMPLO_USUARIO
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

if st.button(cfg.TEXTO_BOTON_GIRAR):

    # ======================================
    # VALIDACIÓN: USUARIO VACÍO
    # ======================================

    if not usuario:

        st.session_state.resultado = None
        st.session_state.usuario_resultado = None

        st.markdown(
            f'<div class="mensaje-advertencia" role="alert">'
            f'{escape(cfg.TEXTO_USUARIO_VACIO)}'
            f'</div>',
            unsafe_allow_html=True
        )

    else:

        # ==================================
        # OBTENER ASIGNACIÓN
        # ==================================

        asignacion = obtener_asignacion(usuario)

        # ==================================
        # VALIDACIÓN: USUARIO NO ENCONTRADO
        # ==================================

        if asignacion is None:

            st.session_state.resultado = None
            st.session_state.usuario_resultado = None

            st.markdown(
                f'<div class="mensaje-error" role="alert">'
                f'{escape(cfg.TEXTO_USUARIO_NO_ENCONTRADO)}'
                f'</div>',
                unsafe_allow_html=True
            )

        else:

            st.session_state.resultado = None
            st.session_state.usuario_resultado = None

            # ==============================
            # ANIMACIÓN DE SANTA CLAUS
            # ==============================

            mostrar_santa()

            # ==============================
            # GIRAR RULETA
            # ==============================

            girar_ruleta()

            # ==============================
            # GUARDAR RESULTADO
            # ==============================

            st.session_state.resultado = asignacion
            st.session_state.usuario_resultado = usuario


# ==========================================
# MOSTRAR RESULTADO
# ==========================================

if (
    st.session_state.resultado is not None
    and st.session_state.usuario_resultado == usuario
):

    mostrar_resultado(
        st.session_state.resultado
    )


# ==========================================
# PIE DE PÁGINA
# ==========================================

st.divider()

st.caption(
    cfg.TEXTO_PIE_PAGINA
)