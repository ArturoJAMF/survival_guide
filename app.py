import streamlit as st

st.set_page_config(page_title="Survival Guide", page_icon="📱")

# =============================
# DATOS DE LAS SECCIONES
# =============================

sections = {
    "La Cámara de las Reglas": {
        "contenido": """
        - La asistencia es obligatoria.
        - Se debe respetar a compañeros y docentes.
        - No se permite plagio.
        - Las tareas deben entregarse en tiempo y forma.
        """,
        "preguntas": [
            {
                "pregunta": "¿Está permitido el plagio?",
                "opciones": ["Sí", "No"],
                "respuesta": "No",
            },
            {
                "pregunta": "¿La asistencia es obligatoria?",
                "opciones": ["Sí", "No"],
                "respuesta": "Sí",
            },
        ],
    },
    "El Oráculo de las Notas": {
        "contenido": """
        Evaluación:
        - Proyectos: 40%
        - Prácticas: 30%
        - Examen: 20%
        - Participación: 10%
        """,
        "preguntas": [
            {
                "pregunta": "¿Qué porcentaje valen los proyectos?",
                "opciones": ["20%", "40%", "10%"],
                "respuesta": "40%",
            },
            {
                "pregunta": "¿Cuánto vale la participación?",
                "opciones": ["10%", "30%", "50%"],
                "respuesta": "10%",
            },
        ],
    },
    "Skills a desbloquear": {
        "contenido": """
        Objetivo General:
        Desarrollar aplicaciones móviles funcionales.

        Objetivos Particulares:
        - Diseñar interfaces móviles.
        - Consumir APIs.
        - Implementar bases de datos.
        - Publicar aplicaciones.
        """,
        "preguntas": [
            {
                "pregunta": "¿La materia enseña consumo de APIs?",
                "opciones": ["Sí", "No"],
                "respuesta": "Sí",
            },
            {
                "pregunta": "¿Se aprenderá a desarrollar apps móviles?",
                "opciones": ["Sí", "No"],
                "respuesta": "Sí",
            },
        ],
    },
    "La Línea del Tiempo": {
        "contenido": """
        Fechas importantes:
        - Primer parcial: 15 de septiembre.
        - Segundo parcial: 20 de octubre.
        - Proyecto final: 10 de diciembre.
        - Examen final: 15 de diciembre.
        """,
        "preguntas": [
            {
                "pregunta": "¿Cuándo es el proyecto final?",
                "opciones": ["10 de diciembre", "15 de septiembre", "20 de octubre"],
                "respuesta": "10 de diciembre",
            },
            {
                "pregunta": "¿Cuándo es el segundo parcial?",
                "opciones": ["20 de octubre", "15 de diciembre", "10 de diciembre"],
                "respuesta": "20 de octubre",
            },
        ],
    },
}

# =============================
# VARIABLES DE SESIÓN
# =============================

if "desbloqueadas" not in st.session_state:
    st.session_state.desbloqueadas = ["La Cámara de las Reglas"]

if "completadas" not in st.session_state:
    st.session_state.completadas = []

# =============================
# INTERFAZ
# =============================

st.title("📱 Survival Guide: El Reto Móvil")
st.write(
    "Bienvenido estudiante. Sobrevive a Programación Móvil desbloqueando cada sección."
)

# Orden de navegación
orden = list(sections.keys())

for i, section_name in enumerate(orden):

    if section_name in st.session_state.desbloqueadas:

        with st.expander(section_name, expanded=False):

            st.subheader(section_name)
            st.write(sections[section_name]["contenido"])

            st.markdown("---")
            st.subheader("Responde correctamente las preguntas")

            correctas = 0

            for idx, pregunta in enumerate(sections[section_name]["preguntas"]):

                respuesta_usuario = st.radio(
                    pregunta["pregunta"],
                    pregunta["opciones"],
                    key=f"{section_name}_{idx}",
                )

                if respuesta_usuario == pregunta["respuesta"]:
                    correctas += 1

            st.write(f"Preguntas correctas: {correctas}/2")

            compromiso = st.checkbox(
                "Acepto el compromiso de continuar aprendiendo.",
                key=f"compromiso_{section_name}",
            )

            # DESBLOQUEO
            if correctas == 2 and compromiso:

                if section_name not in st.session_state.completadas:
                    st.session_state.completadas.append(section_name)
                    st.success("¡Sección completada!")

                # Desbloquear siguiente sección
                if i + 1 < len(orden):
                    siguiente = orden[i + 1]

                    if siguiente not in st.session_state.desbloqueadas:
                        st.session_state.desbloqueadas.append(siguiente)
                        st.success(f"Has desbloqueado: {siguiente}")

            elif correctas < 2:
                st.warning("Debes contestar correctamente las 2 preguntas.")

            elif not compromiso:
                st.error(
                    "Debes aceptar el compromiso para desbloquear la siguiente sección."
                )

    else:
        st.info(f"🔒 {section_name} está bloqueada.")

# =============================
# FINAL
# =============================

if len(st.session_state.completadas) == len(orden):
    st.balloons()
    st.success("🎉 Has sobrevivido al reto de Programación Móvil.")
