import time
from html import escape

import streamlit as st
import config as cfg


# ==========================================
# ANIMACIÓN DE RULETA
# ==========================================

def girar_ruleta():

    # ======================================
    # ELEMENTOS DE ANIMACIÓN
    # ======================================

    zona_ruleta = st.empty()
    progreso = st.progress(0)

    # ======================================
    # LUCES DE LA RULETA
    # ======================================

    luces = [
        "🟡 ⚪ ⚪ ⚪",
        "⚪ 🟡 ⚪ ⚪",
        "⚪ ⚪ 🟡 ⚪",
        "⚪ ⚪ ⚪ 🟡"
    ]

    # ======================================
    # CANTIDAD DE PASOS
    # ======================================

    total_pasos = max(
        1,
        cfg.TOTAL_PASOS_RULETA
    )

    # ======================================
    # EJECUTAR ANIMACIÓN
    # ======================================

    for i in range(total_pasos):

        # ----------------------------------
        # HTML CORREGIDO
        # ----------------------------------
        # Las etiquetas comienzan sin sangría.
        # Evitamos estilos HTML multilínea.

        zona_ruleta.markdown(
            f"""
<div class="ruleta-animada">
<h2 class="texto-girando">{escape(cfg.TEXTO_GIRANDO)}</h2>
<div class="luces">{luces[i % 4]}</div>
<p class="texto-animacion">{escape(cfg.TEXTO_ANIMACION)}</p>
</div>
""",
            unsafe_allow_html=True
        )

        # ==================================
        # ACTUALIZAR BARRA DE PROGRESO
        # ==================================

        progreso.progress(
            int(
                (i + 1)
                / total_pasos
                * 100
            )
        )

        # ==================================
        # DESACELERACIÓN PROGRESIVA
        # ==================================

        time.sleep(
            cfg.VELOCIDAD_INICIAL_RULETA
            + i * cfg.DESACELERACION_RULETA
        )

    # ======================================
    # LIMPIAR ANIMACIÓN
    # ======================================

    zona_ruleta.empty()
    progreso.empty()


# ==========================================
# MOSTRAR RESULTADO
# ==========================================

def mostrar_resultado(resultado):

    # ======================================
    # PROTEGER EL TEXTO DEL RESULTADO
    # ======================================

    resultado_seguro = escape(
        str(resultado)
    )

    # ======================================
    # OBTENER COLORES PERSONALIZADOS
    # ======================================

    color_decoracion = cfg.COLOR_DECORACION_RESULTADO

    color_titulo = cfg.COLOR_TITULO_RESULTADO

    color_nombre = cfg.COLOR_NOMBRE_RESULTADO

    color_mensaje = cfg.COLOR_MENSAJE_FINAL

    # ======================================
    # OBTENER TEXTOS PERSONALIZADOS
    # ======================================

    texto_decoracion = escape(
        cfg.TEXTO_RESULTADO_DECORACION
    )

    texto_titulo = escape(
        cfg.TEXTO_RESULTADO_TITULO
    )

    texto_mensaje = escape(
        cfg.TEXTO_RESULTADO_FINAL
    )

    # ======================================
    # TARJETA DE RESULTADO
    # ======================================
    #
    # IMPORTANTE:
    # No utilizar sangrías al comienzo
    # de las líneas HTML.
    #
    # Los estilos van en una sola línea.
    # ======================================

    st.markdown(
        f"""
<div class="resultado-navidad">
<div style="color:{color_decoracion};font-size:38px;">{texto_decoracion}</div>
<div style="color:{color_titulo};font-size:20px;font-weight:bold;margin-top:20px;">{texto_titulo}</div>
<div style="color:{color_nombre};font-size:30px;font-weight:bold;margin-top:20px;">{resultado_seguro}</div>
<div style="color:{color_mensaje};font-size:16px;margin-top:20px;">{texto_mensaje}</div>
</div>
""",
        unsafe_allow_html=True
    )
