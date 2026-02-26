import streamlit as st
import base64

# 1. Configuración de la página
st.set_page_config(page_title="Dibujo Interactivo", layout="centered")

# 2. Estilo CSS para fondo oscuro y centrado
st.markdown("""
    <style>
    .stApp {
        background-color: #1a1a1a;
        display: flex;
        justify-content: center;
        align-items: center;
    }
    .container {
        text-align: center;
        margin-top: 100px;
    }
    .drawing {
        width: 350px;
        cursor: pointer;
        transition: transform 0.2s;
    }
    .drawing:hover {
        transform: scale(1.05);
    }
    .drawing:active {
        transform: scale(0.95);
    }
    </style>
""", unsafe_allow_html=True)

# Función para leer archivos y pasarlos a la web
def get_base64(file_path):
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

try:
    # 3. Cargar la imagen y el audio (asegúrate que se llamen así en GitHub)
    img_b64 = get_base64("drawing.png")
    audio_b64 = get_base64("audio.mp3")

    # 4. El "corazón" del juego: HTML + JavaScript
    # Esto hace que al hacer clic en la imagen, el audio suene
    html_code = f"""
    <div class="container">
        <img src="data:image/png;base64,{img_b64}" class="drawing" onclick="playAudio()">
        <audio id="myAudio">
            <source src="data:audio/mp3;base64,{audio_b64}" type="audio/mp3">
        </audio>
    </div>

    <script>
    function playAudio() {{
        var audio = document.getElementById("myAudio");
        audio.currentTime = 0; // Reinicia el audio si hacen clic rápido
        audio.play();
    }}
    </script>
    """

    st.components.v1.html(html_code, height=500)

except FileNotFoundError:
    st.error("❌ Error: No encuentro 'drawing.png' o 'audio.mp3'. Revisa que los nombres en GitHub sean exactos.")

# Mensaje para tu hijo debajo del dibujo
st.markdown("<p style='text-align: center; color: white; opacity: 0.5;'>¡Haz clic en el dibujo para escuchar!</p>", unsafe_allow_html=True)