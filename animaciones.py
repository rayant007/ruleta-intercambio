import time
from html import escape

import streamlit as st
import config as cfg


# ==========================================
# NIEVE DECORATIVA
# ==========================================

def mostrar_nieve():

    copos = ""

    for i in range(cfg.CANTIDAD_COPOS):

        posicion = (i * 37) % 100

        duracion = (
            cfg.VELOCIDAD_COPOS_BASE
            + (i % max(1, cfg.VARIACION_VELOCIDAD_COPOS))
        )

        retraso = -(i % 10)

        copos += (
            f'<span class="nieve" '
            f'style="left:{posicion}%;'
            f'animation-duration:{duracion}s;'
            f'animation-delay:{retraso}s;">'
            f'❄</span>'
        )

    st.markdown(
        copos,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="nieve-acumulada"></div>',
        unsafe_allow_html=True
    )


# ==========================================
# ANIMACIÓN DE SANTA CLAUS
# ==========================================

def mostrar_santa():

    animacion = st.empty()

    animacion.markdown(
        f"""
        <div class="santa">
            <div class="santa-trineo">
                {escape(cfg.TEXTO_SANTA)}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    time.sleep(cfg.TIEMPO_SANTA)

    animacion.empty()