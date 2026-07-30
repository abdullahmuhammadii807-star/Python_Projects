import streamlit as st
import os

# Page Configuration
st.set_page_config(
    page_title="Happy Birthday Malaika 💖",
    page_icon="💖",
    layout="centered"
)

# Custom Styling & CSS Animations
st.markdown("""
<style>
    /* Gradient Background */
    .stApp {
        background: linear-gradient(180deg, #ffd6e7, #fff0f6);
        text-align: center;
    }
    
    /* Reveal Button Styling */
    div.stButton > button {
        background-color: #ff5c8a !important;
        color: white !important;
        font-size: 26px !important;
        font-weight: bold !important;
        padding: 18px 36px !important;
        border-radius: 50px !important;
        border: none !important;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2) !important;
        margin: 50px auto !important;
        display: block !important;
        transition: transform 0.2s ease-in-out !important;
    }

    div.stButton > button:hover {
        transform: scale(1.05) !important;
    }

    /* Heading Styling */
    .title-text {
        color: #ff3b7a;
        font-size: 38px;
        font-weight: bold;
        margin-bottom: 25px;
    }

    /* Message Card Styling */
    .card {
        background: white;
        padding: 20px;
        margin: 20px auto;
        border-radius: 20px;
        font-size: 22px;
        color: #333;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        max-width: 85%;
    }

    /* Floating Hearts Animation */
    .heart {
        position: fixed;
        bottom: -50px;
        font-size: 28px;
        animation: fly 6s linear infinite;
        z-index: 9999;
    }

    @keyframes fly {
        0% { transform: translateY(0); opacity: 1; }
        100% { transform: translateY(-120vh); opacity: 0; }
    }
</style>
""", unsafe_allow_html=True)

# Session State to handle reveal button click
if "revealed" not in st.session_state:
    st.session_state.revealed = False

# Screen 1: Start Button
if not st.session_state.revealed:
    st.markdown("<br><br>", unsafe_allow_html=True)
    if st.button("💖 Press to Reveal 💖"):
        st.session_state.revealed = True
        st.rerun()

# Screen 2: Revealed Content
else:
    # Trigger Floating Hearts Animation via HTML/JS
    st.components.v1.html("""
    <script>
        const emojis = ["💋","🥰","💗","❤️","💕","💖","💞","🌸","✨","👑"];
        
        function createHeart() {
            const heart = window.parent.document.createElement("div");
            heart.className = "heart";
            heart.innerText = emojis[Math.floor(Math.random() * emojis.length)];
            heart.style.left = Math.random() * 100 + "vw";
            heart.style.fontSize = (25 + Math.random() * 30) + "px";
            window.parent.document.body.appendChild(heart);
            setTimeout(() => heart.remove(), 6000);
        }
        
        setInterval(createHeart, 120);
    </script>
    """, height=0)

    # Main Birthday Message & Photos
    st.markdown("<h1 class='title-text'>Happy Birthday Malaika 🥰</h1>", unsafe_allow_html=True)

    # Photo 1 & Card 1
    if os.path.exists("malaika1.jpg"):
        st.image("malaika1.jpg", use_container_width=True)
    st.markdown("<div class='card'>I love you soooo much princess 💗</div>", unsafe_allow_html=True)

    # Photo 2 & Card 2
    if os.path.exists("malaika2.jpg"):
        st.image("malaika2.jpg", use_container_width=True)
    st.markdown("<div class='card'>Even the moon is inspired by your beauty 🌙✨</div>", unsafe_allow_html=True)

    # Photo 3 & Card 3
    if os.path.exists("malaika3.jpg"):
        st.image("malaika3.jpg", use_container_width=True)
    st.markdown("<div class='card'>My queen without crown 👑❤️</div>", unsafe_allow_html=True)

    # Final Card
    st.markdown("<div class='card'>May your smile always stay beautiful ✨💖</div>", unsafe_allow_html=True)