import streamlit as st
from datetime import datetime

# 🎨 Page setup
st.set_page_config(page_title="Smart Mood Detector 😊", page_icon="🎭", layout="centered")

# 🕒 Header
st.title("🎭 Smart Mood Detector")
st.caption(f"Today: {datetime.now().strftime('%A, %d %B %Y | %I:%M %p')}")

# 🧠 Mood response dictionary
responses = {
    "happy": ("😄 You look happy! Keep smiling 😊", "green"),
    "sad": ("😔 You seem a bit down... Everything will be okay 🌈", "blue"),
    "angry": ("😤 Looks like you're angry! Take a deep breath 🧘", "orange"),
    "tired": ("😴 Feeling tired? Time to rest 😴", "purple"),
    "confused": ("🤔 Hmm... You look confused! Think calmly 🔍", "gray"),
    "excited": ("🤩 You look super excited! Let's go 🚀", "red")
}

# 💬 Ask user for mood (optional manual choice)
st.subheader("Choose your mood manually (optional):")
mood_choice = st.radio(
    "Choose mood:",
    ["😄 Happy", "😔 Sad", "😤 Angry", "😴 Tired", "🤔 Confused", "🤩 Excited"],
    horizontal=True,
    key="manual_mood"
)

# 📸 Upload image
st.write("Or upload your photo — the app will try to guess your mood from the image name 👇")
uploaded = st.file_uploader("Upload your mood image:", type=["jpg", "png", "jpeg"])

detected_mood = None

if uploaded:
    st.image(uploaded, caption="Your Mood Picture", use_container_width=True)
    filename = uploaded.name.lower()

    # Check if filename contains any known mood keyword
    for key in responses.keys():
        if key in filename:
            detected_mood = key
            break

    if detected_mood:
        msg, color = responses[detected_mood]
        st.markdown(f"<h3 style='color:{color}; text-align:center;'>{msg}</h3>", unsafe_allow_html=True)
        st.success("✅ Mood detected from image filename!")
    else:
        st.warning("😕 Couldn't detect mood from image name — please select manually above.")
else:
    # If no image, show manual mood message
    mood_map = {
        "😄 Happy": "happy",
        "😔 Sad": "sad",
        "😤 Angry": "angry",
        "😴 Tired": "tired",
        "🤔 Confused": "confused",
        "🤩 Excited": "excited"
    }
    selected_key = mood_map[mood_choice]
    msg, color = responses[selected_key]
    st.markdown(f"<h3 style='color:{color}; text-align:center;'>{msg}</h3>", unsafe_allow_html=True)

# 💫 Footer
st.divider()
st.caption("Made with ❤️ using Streamlit | Smart Mood Detector v2 | @SantoshAI")
