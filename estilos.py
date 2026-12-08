from string import Template

import streamlit as st
import config as cfg


def aplicar_estilos():

    css = Template("""
    <style>

    /* ======================================
       FONDO GENERAL
    ====================================== */

    .stApp {
        background: linear-gradient(
            135deg,
            $COLOR_FONDO_1 0%,
            $COLOR_FONDO_2 55%,
            $COLOR_FONDO_3 100%
        );
    }

    h1, h2, h3 {
        text-align: center;
    }

    p, label {
        color: $COLOR_TEXTOS_GENERALES !important;
    }


    /* ======================================
       ENCABEZADO
    ====================================== */

    .titulo-navidad {
        color: $COLOR_TITULO !important;
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        line-height: 1.3;
    }

    .subtitulo-navidad {
        color: $COLOR_SUBTITULO !important;
        text-align: center;
        font-size: 25px;
        font-weight: 400;
        line-height: 1.4;
    }


    /* ======================================
       BOTÓN GIRAR
    ====================================== */

    div.stButton > button {
        background: linear-gradient(
            135deg,
            $COLOR_BOTON_1,
            $COLOR_BOTON_2
        );

        color: $COLOR_TEXTO_BOTON !important;

        border: 2px solid $COLOR_BORDE_BOTON;
        border-radius: 14px;

        font-size: 22px;
        font-weight: bold;

        min-height: 65px;
        width: 100%;

        box-shadow:
            0 4px 18px rgba(245,198,109,0.25);
    }

    div.stButton > button:hover {
        background: $COLOR_BOTON_HOVER;
        color: $COLOR_TEXTO_BOTON !important;
        border-color: $COLOR_BORDE_BOTON;
    }


    /* ======================================
       CAMPO DE USUARIO
    ====================================== */

    div[data-testid="stTextInput"] label p {
        color: $COLOR_ETIQUETA_USUARIO !important;
    }

    div[data-testid="stTextInput"] input {
        background-color: $COLOR_FONDO_USUARIO;
        color: $COLOR_TEXTO_USUARIO !important;

        border: 2px solid $COLOR_BORDE_USUARIO;
        border-radius: 10px;
    }

    div[data-testid="stTextInput"] input::placeholder {
        color: $COLOR_EJEMPLO_USUARIO !important;
        opacity: 1;
    }


    /* ======================================
       SEPARADORES
    ====================================== */

    hr {
        border-color: $COLOR_SEPARADORES !important;
    }


    /* ======================================
       MENSAJES
    ====================================== */

    .mensaje-advertencia {
        background: $COLOR_FONDO_USUARIO_VACIO;

        color: $COLOR_TEXTO_USUARIO_VACIO !important;

        border: 2px solid $COLOR_BORDE_USUARIO_VACIO;
        border-radius: 10px;

        padding: 15px 20px;
        font-size: 16px;
        font-weight: 500;
        margin-top: 15px;
    }

    .mensaje-error {
        background: $COLOR_FONDO_USUARIO_NO_ENCONTRADO;

        color: $COLOR_TEXTO_USUARIO_NO_ENCONTRADO !important;

        border: 2px solid $COLOR_BORDE_USUARIO_NO_ENCONTRADO;
        border-radius: 10px;

        padding: 15px 20px;
        font-size: 16px;
        font-weight: 500;
        margin-top: 15px;
    }


    /* ======================================
       COPOS DE NIEVE
    ====================================== */

    .nieve {
        position: fixed;
        top: -30px;

        color: $COLOR_COPOS;
        font-size: ${TAMANO_COPOS}px;

        pointer-events: none;
        z-index: 1;

        animation: caer linear infinite;
    }

    @keyframes caer {
        0% {
            transform: translateY(-30px);
            opacity: 0;
        }

        10% {
            opacity: 0.8;
        }

        90% {
            opacity: 0.8;
        }

        100% {
            transform: translateY(110vh);
            opacity: 0;
        }
    }


    /* ======================================
       NIEVE ACUMULADA
    ====================================== */

    .nieve-acumulada {
        position: fixed;

        bottom: 0;
        left: 0;

        width: 100%;
        height: 0;

        pointer-events: none;
        z-index: 2;

        overflow: visible;

        background: linear-gradient(
            to bottom,
            $COLOR_NIEVE_SUPERIOR 0%,
            $COLOR_NIEVE_CENTRAL 55%,
            $COLOR_NIEVE_INFERIOR 100%
        );

        box-shadow:
            0 -4px 12px rgba(255,255,255,0.15),
            inset 0 5px 8px rgba(255,255,255,0.7);

        animation:
            acumular-nieve
            ${TIEMPO_ACUMULACION_NIEVE}s
            ease-out forwards;
    }

    @keyframes acumular-nieve {
        0% {
            height: 0;
        }

        100% {
            height: ${ALTURA_NIEVE}px;
        }
    }


    /* ======================================
       COLINAS BLANCAS
    ====================================== */

    .nieve-acumulada::before {
        content: "";

        position: absolute;

        bottom: calc(100% - 18px);
        left: -10%;

        width: 120%;
        height: 45px;

        background: linear-gradient(
            to bottom,
            $COLOR_COLINA_BLANCA_1,
            $COLOR_COLINA_BLANCA_2
        );

        border-radius: 50% 45% 0 0;

        clip-path: polygon(
            0% 65%,
            10% 45%,
            22% 55%,
            35% 30%,
            48% 45%,
            60% 25%,
            75% 45%,
            88% 30%,
            100% 55%,
            100% 100%,
            0% 100%
        );
    }


    /* ======================================
       COLINAS AZULADAS
    ====================================== */

    .nieve-acumulada::after {
        content: "";

        position: absolute;

        bottom: calc(100% - 30px);
        left: -5%;

        width: 110%;
        height: 42px;

        background: linear-gradient(
            to bottom,
            $COLOR_COLINA_AZUL_1,
            $COLOR_COLINA_AZUL_2
        );

        clip-path: polygon(
            0% 70%,
            12% 55%,
            25% 70%,
            40% 40%,
            55% 65%,
            70% 35%,
            85% 60%,
            100% 45%,
            100% 100%,
            0% 100%
        );

        opacity: 0.85;
    }


    /* ======================================
       SANTA CLAUS
    ====================================== */

    .santa {
        position: relative;

        width: 100%;
        overflow: hidden;

        height: 95px;
        margin: 15px 0;
    }

    .santa-trineo {
        position: absolute;

        font-size: 55px;
        white-space: nowrap;

        animation:
            santa-volando
            ${TIEMPO_SANTA}s
            linear forwards;
    }

    @keyframes santa-volando {
        0% {
            left: -200px;
            transform: translateY(25px);
        }

        50% {
            transform: translateY(0px);
        }

        100% {
            left: 110%;
            transform: translateY(20px);
        }
    }


    /* ======================================
       RULETA
    ====================================== */

    .ruleta-animada {
        background: linear-gradient(
            135deg,
            $COLOR_ANIMACION_1,
            $COLOR_ANIMACION_2
        );

        border: 3px solid $COLOR_BORDE_ANIMACION;
        border-radius: 20px;

        padding: 30px;
        text-align: center;

        box-shadow:
            0 0 25px rgba(245,198,109,0.2);
    }

    .texto-girando {
        color: $COLOR_TEXTO_GIRANDO !important;
        text-align: center;
    }

    .texto-animacion {
        color: $COLOR_TEXTO_ANIMACION !important;
        text-align: center;
    }

    .luces {
        font-size: 42px;
        text-align: center;

        animation: brillo 0.7s infinite alternate;
    }

    @keyframes brillo {
        from {
            filter: brightness(0.8);
        }

        to {
            filter: brightness(1.5);
        }
    }


    /* ======================================
       RESULTADO
    ====================================== */

    .resultado-navidad {
        background: linear-gradient(
            135deg,
            $COLOR_RESULTADO_1,
            $COLOR_RESULTADO_2
        );

        padding: 35px;
        border-radius: 20px;

        border: 3px solid $COLOR_BORDE_RESULTADO;

        text-align: center;
        color: white;

        box-shadow:
            0 8px 25px rgba(0,0,0,0.3);

        animation: aparecer 0.8s ease-out;
    }

    @keyframes aparecer {
        from {
            opacity: 0;
            transform: scale(0.9);
        }

        to {
            opacity: 1;
            transform: scale(1);
        }
    }


    /* ======================================
       PIE DE PÁGINA
    ====================================== */

    div[data-testid="stCaptionContainer"] p {
        color: $COLOR_PIE_PAGINA !important;
        text-align: center;
    }

    </style>
    """)

    # Sustituye las variables CSS por los valores
    # definidos en config.py.
    estilos_finales = css.substitute(vars(cfg))

    st.markdown(
        estilos_finales,
        unsafe_allow_html=True
    )