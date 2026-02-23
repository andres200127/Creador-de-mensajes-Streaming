"""
Generador de mensajes para cuentas de streaming - Versión Web.
Abre en el navegador desde PC o celular.
"""

import random
import streamlit as st

def generar_pin():
    return str(random.randint(1000, 9999))

def crear_mensaje(plataforma, correo, contraseña, numero_perfil, pin=None):
    emoji_plataforma = "🎬"
    lineas = [
        f"✨ {plataforma.upper()} {emoji_plataforma}",
        f"📧 Correo: {correo}",
        f"🔐 Contraseña: {contraseña}",
        f"👤 Perfil: {numero_perfil}",
    ]
    if pin is not None:
        lineas.append(f"🔢 PIN: {pin}")
    lineas.append("")
    lineas.append("⚠ Importante: • Esta cuenta es para un solo dispositivo. Garantía 28 días")
    return "\n".join(lineas)

st.set_page_config(
    page_title="Generador de mensajes",
    page_icon="📱",
    layout="centered",
)

st.title("📱 Generador de mensajes para cuentas")
st.caption("Usa desde PC o celular — mismo correo y contraseña, perfiles en orden, PINs aleatorios.")

with st.form("form_mensajes"):
    plataforma = st.text_input(
        "Plataforma (ej: Netflix, Disney+, HBO)",
        value="Netflix",
        placeholder="Netflix",
    )
    cantidad = st.number_input(
        "¿Cuántos mensajes?",
        min_value=1,
        max_value=100,
        value=5,
        step=1,
    )
    lleva_pin = st.checkbox("¿El mensaje lleva PIN?", value=True)
    correo = st.text_input("Correo", placeholder="tu@correo.com")
    contraseña = st.text_input("Contraseña", type="password", placeholder="••••••••")
    enviar = st.form_submit_button("Generar mensajes")

if enviar:
    if not correo:
        correo = "correo@ejemplo.com"
    if not contraseña:
        contraseña = "********"
    if not plataforma.strip():
        plataforma = "Netflix"

    mensajes = []
    for i in range(cantidad):
        pin = generar_pin() if lleva_pin else None
        perfil = i + 1
        msg = crear_mensaje(plataforma.strip(), correo, contraseña, perfil, pin)
        mensajes.append(msg)

    st.success(f"✅ Se generaron {cantidad} mensajes.")

    texto_completo = "\n\n".join(mensajes)
    st.download_button(
        "📥 Descargar todos (.txt)",
        data=texto_completo,
        file_name="mensajes_generados.txt",
        mime="text/plain",
    )

    st.divider()
    st.subheader("Mensajes generados")
    for i, msg in enumerate(mensajes, 1):
        with st.expander(f"Perfil {i}"):
            st.text(msg)
            st.code(msg, language=None)
