import streamlit as st
import random

# Configuración básica de la aplicación (Fondo por defecto de Streamlit)
st.set_page_config(page_title="Desafío de Código de Kevin", page_icon="⚡", layout="wide")

# Inicialización del juego
if "vidas" not in st.session_state:
    st.session_state.vidas = 3
if "respuestas_correctas" not in st.session_state:
    st.session_state.respuestas_correctas = {}

# Banco completo de preguntas (5 niveles con 5 ejercicios cada uno)
banco_preguntas = {
    "Básico": {
        "1. Botón dinámico": {"q": "¿Qué etiqueta HTML se usa para colocar un BOTÓN en la pantalla?", "a": "button", "pista": "Empieza por 'b' y termina en 'n' (en inglés)."},
        "2. Título principal": {"q": "¿Qué etiqueta se usa para el título más grande e importante?", "a": "h1", "pista": "Es una letra 'h' acompañada de un número muy bajo."},
        "3. Párrafo corto": {"q": "¿Qué etiqueta define un párrafo de texto normal?", "a": "p", "pista": "Es una sola letra. La primera de la palabra 'Párrafo'."},
        "4. Imagen o foto": {"q": "¿Qué etiqueta corta se usa para mostrar una imagen?", "a": "img", "pista": "Son tres consonantes. Abreviatura de 'image'."},
        "5. Caja contenedora": {"q": "¿Qué etiqueta crea una caja o división invisible?", "a": "div", "pista": "Tres letras. Viene de la palabra 'division'."}
    },
    "Intermedio": {
        "1. Color de letras": {"q": "¿Qué propiedad de CSS cambia el COLOR de las letras?", "a": "color", "pista": "Se escribe exactamente igual que 'color' en español."},
        "2. Color de fondo": {"q": "¿Qué propiedad cambia el fondo de la pantalla?", "a": "background-color", "pista": "Une la palabra fondo (en inglés) con color mediante un guion."},
        "3. Tamaño de fuente": {"q": "¿Qué propiedad define el tamaño de la letra?", "a": "font-size", "pista": "Usa la palabra 'font' seguida de un guion y la palabra tamaño en inglés."},
        "4. Relleno interno": {"q": "¿Qué propiedad añade espacio o relleno dentro de una caja?", "a": "padding", "pista": "Empieza por 'p' y contiene una doble 'd'."},
        "5. Bordes redondos": {"q": "¿Qué propiedad CSS redondea las esquinas de una caja?", "a": "border-radius", "pista": "Lleva la palabra 'border' seguida del término matemático para el radio."}
    },
    "Intermedio-superior": {
        "1. Alerta flotante": {"q": "¿Qué comando de JavaScript lanza una ventana de alerta en la pantalla?", "a": "alert", "pista": "Es la palabra exacta para un aviso de 'alerta'."},
        "2. Mensaje en consola": {"q": "¿Qué comando escribe un mensaje oculto en la consola?", "a": "console.log", "pista": "Empieza por la palabra 'console' seguida de un punto y tres letras."},
        "3. Redondear abajo": {"q": "¿Qué herramienta matemática redondea un número hacia abajo?", "a": "Math.floor", "pista": "Usa el objeto 'Math' y la palabra suelo en inglés ('floor')."},
        "4. Acción de clic": {"q": "¿Qué evento de JavaScript se ejecuta al hacer un clic?", "a": "onclick", "pista": "Une la palabra 'on' con la acción de pulsar el ratón."},
        "5. Seleccionar por ID": {"q": "¿Qué comando busca un elemento de la página usando su ID?", "a": "getElementById", "pista": "Respeta las mayúsculas: 'get' + 'Element' + 'By' + 'Id'."}
    },
    "Avanzado": {
        "1. Enlace o link": {"q": "¿Qué etiqueta HTML crea un enlace para ir a otra web?", "a": "a", "pista": "Es una única letra. La primera del abecedario."},
        "2. Origen de imagen": {"q": "¿Qué propiedad de la imagen define la ruta del archivo?", "a": "src", "pista": "Tres letras. Abreviatura de la palabra 'source'."},
        "3. Destino de enlace": {"q": "¿Qué propiedad del enlace guarda la dirección URL?", "a": "href", "pista": "Cuatro letras. Empieza por 'h' and termina en 'f'."},
        "4. Lista numerada": {"q": "¿Qué etiqueta crea una lista ordenada con números?", "a": "ol", "pista": "Dos letras. Significa 'Ordered List'."},
        "5. Elemento de lista": {"q": "¿Qué etiqueta define cada renglón o ítem de una lista?", "a": "li", "pista": "Dos letras. Significa 'List Item'."}
    },
    "Muy avanzado": {
        "1. Variable fija": {"q": "¿Qué palabra clave declara una variable que nunca cambia de valor?", "a": "const", "pista": "Son las primeras cinco letras de la palabra 'constante'."},
        "2. Variable cambiante": {"q": "¿Qué palabra clave moderna declara una variable que sí cambia?", "a": "let", "pista": "Tiene solo tres letras. Reemplazó a la antigua palabra 'var'."},
        "3. Condicional": {"q": "¿Qué palabra inicia una condición lógica (Si pasa esto...)?", "a": "if", "pista": "Son dos letras. Es la palabra 'si' condicional en inglés."},
        "4. Bucle repetitivo": {"q": "¿Qué palabra inicia un bucle para repetir un código?", "a": "for", "pista": "Tres letras. Significa 'para' en inglés."},
        "5. Bloque de código": {"q": "¿Qué palabra define un bloque de código reutilizable con nombre?", "a": "function", "pista": "Es la palabra 'función' escrita en inglés (sin tilde y con 'ct')."}
    }
}

# Contar cuántas preguntas totales se han respondido
total_preguntas = 25
respondidas_actualmente = len(st.session_state.respuestas_correctas)

# -------------------------------------------------------------------
# BARRA LATERAL (Navegación con indicadores visuales de completado)
# -------------------------------------------------------------------
st.sidebar.title("Streamlit App")
st.sidebar.caption("⚡ Contrarreloj")
st.sidebar.divider()

st.sidebar.subheader("📚 Navegación")
nivel_sel = st.sidebar.radio(
    "Nivel",
    ["Básico", "Intermedio", "Intermedio-superior", "Avanzado", "Muy avanzado"]
)

# Creamos la lista de ejercicios añadiendo un chulito si ya fue resuelto
opciones_menu_ejercicios = []
for ej in list(banco_preguntas[nivel_sel].keys()):
    id_verificacion = f"{nivel_sel}_{ej}"
    if id_verificacion in st.session_state.respuestas_correctas:
        opciones_menu_ejercicios.append(f"✅ {ej}")
    else:
        opciones_menu_ejercicios.append(ej)

ejercicio_sel_interfaz = st.sidebar.radio(
    "Ejercicio",
    opciones_menu_ejercicios
)

# Limpiar el nombre seleccionado para buscarlo correctamente en el diccionario sin el chulito
ejercicio_sel = ejercicio_sel_interfaz.replace("✅ ", "")

# -------------------------------------------------------------------
# BLOQUEO DE PORTAPAPELES (Anti-Pegar)
# -------------------------------------------------------------------
st.components.v1.html("""
<script>
    window.parent.document.addEventListener('paste', function (e) {
        e.preventDefault();
        alert('❌ ¡No se vale pegar! Tienes que escribir el código a mano.');
    });
</script>
""", height=0)

# -------------------------------------------------------------------
# PANTALLA PRINCIPAL
# -------------------------------------------------------------------

# COMPROBACIÓN DE VICTORIA FINAL (Si ya tiene todas con chulito)
if respondidas_actualmente == total_preguntas:
    st.snow()
    st.balloons()
    st.markdown("<h1 style='text-align: center;'>🏆 ¡MAPA COMPLETADO CON ÉXITO! 🏆</h1>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; color: #27AE60;'>✨ ¡TIENES POTENCIAL! ✨</h2>", unsafe_allow_html=True)
    st.write("### ¡Has demostrado ser un verdadero maestro del código superando todos los retos de Kevin!")
    
    if st.button("🔄 Jugar de nuevo"):
        st.session_state.vidas = 3
        st.session_state.respuestas_correctas = {}
        st.rerun()

else:
    st.write("# 🗺️ ¡La Búsqueda del Tesoro Mágico!")
    st.write("### 👨‍💻 Un reto exclusivo creado por: **Kevin**")
    st.divider()

    # Mostrar vidas restantes (Desaparecen corazones dinámicamente)
    if st.session_state.vidas > 0:
        st.write(f"### 💖 Vidas: {'❤️ ' * st.session_state.vidas}")
    else:
        st.write("### 💀 Vidas: ❌ ¡Sin vidas restantes!")

    # Si se quedó sin vidas, se bloquea el juego hasta reiniciar
    if st.session_state.vidas <= 0:
        st.error("😭 ¡Te has quedado sin vidas pirata! El barco ha naufragado.")
        if st.button("🔄 Reiniciar Aventura"):
            st.session_state.vidas = 3
            st.session_state.respuestas_correctas = {}
            st.rerun()
    else:
        # Datos de la pregunta activa
        datos_pregunta = banco_preguntas[nivel_sel][ejercicio_sel]
        identificador_unico = f"{nivel_sel}_{ejercicio_sel}"
        
        st.info(f"**Ubicación:** Nivel {nivel_sel} ➔ {ejercicio_sel}")
        st.write(f"### ❓ {datos_pregunta['q']}")
        
        # Comprobar si ya se respondió correctamente esta pregunta antes
        if identificador_unico in st.session_state.respuestas_correctas:
            st.success("✅ ¡Ya resolviste este ejercicio correctamente! Revisa el menú lateral para avanzar a los siguientes.")
        else:
            # Formulario seguro
            with st.form(key=f"formulario_{identificador_unico}"):
                respuesta_usuario = st.text_input("Escribe tu código aquí a mano:", key=f"input_{identificador_unico}")
                boton_enviar = st.form_submit_button("🚀 Verificar Código")
                
                if boton_enviar:
                    respuesta_limpia = respuesta_usuario.strip().lower()
                    respuesta_correcta = datos_pregunta['a'].strip().lower()
                    
                    if respuesta_limpia == respuesta_correcta:
                        st.session_state.respuestas_correctas[identificador_unico] = True
                        st.success("✨ ¡Súper bien! Código correcto.")
                        st.rerun()
                    else:
                        st.session_state.vidas -= 1
                        st.error("❌ ¡Código incorrecto!")
                        st.warning(f"💡 **Pista de Kevin:** {datos_pregunta['pista']}")
                        st.rerun()
