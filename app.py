import streamlit as st
import base64

# CONFIG PAGE
st.set_page_config(
    page_title="Apprendre le français",
    page_icon="🔊",
    layout="centered"
)

# URL brute GitHub vers ton mp3
AUDIO_URL = "https://github.com/b33n-tech/test-sons-lettres/tree/main/lettre-a.mp3"

# CSS bouton géant centré
st.markdown("""
<style>
.main-container {
    display:flex;
    justify-content:center;
    align-items:center;
    height:70vh;
}

.big-btn button {
    width:220px;
    height:220px;
    border-radius:50%;
    font-size:120px;
    font-weight:bold;
    background:#ff4b4b;
    color:white;
    border:none;
    box-shadow:0 8px 20px rgba(0,0,0,0.25);
    transition:0.2s;
}

.big-btn button:hover {
    transform:scale(1.05);
    background:#ff2b2b;
}
</style>
""", unsafe_allow_html=True)

# Titre
st.title("Alphabet Français")

# Centrage
st.markdown('<div class="main-container">', unsafe_allow_html=True)

# Bouton
col1, col2, col3 = st.columns([1,2,1])

with col2:
    if st.button("A", key="a", use_container_width=True):
        st.audio(AUDIO_URL)

st.markdown('</div>', unsafe_allow_html=True)
