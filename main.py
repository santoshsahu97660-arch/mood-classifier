import streamlit as st
from datetime import datetime

# 🎨 Page setup
st.set_page_config(page_title="Mood Detector 😊", page_icon="🎭", layout="centered")

# 🕒 Header
st.title("🎭 Mood Detector App")
st.caption(f"Today: {datetime.now().strftime('%A, %d %B %Y | %I:%M %p')}")

# 💬 Ask user for their mood
st.subheader("How are you feeling today?")
mood = st.radio(
    "Choose your mood:",
    ["😄 Happy", "😔 Sad", "😤 Angry", "😴 Tired", "🤔 Confused", "🤩 Excited"],
    horizontal=True
)

# 🧠 Responses based on mood
responses = {
    "😄 Happy": ("Keep smiling! 😊", "green"),
    "😔 Sad": ("Cheer up! Better days are coming 🌈", "blue"),
    "😤 Angry": ("Take a deep breath... 🧘", "orange"),
    "😴 Tired": ("Get some rest 😴", "purple"),
    "🤔 Confused": ("Every question has an answer — keep searching 🔍", "gray"),
    "🤩 Excited": ("That’s the spirit! Let’s go 🚀", "red")
}

# 🧾 Show message
msg, color = responses[mood]
st.markdown(f"<h3 style='color:{color}; text-align:center;'>{msg}</h3>", unsafe_allow_html=True)

# 📸 Optional: User can upload a selfie
st.write("Want to capture your current mood?")
uploaded = st.file_uploader("Upload an image (optional):", type=["jpg", "png", "jpeg"])

if uploaded:
    st.image(uploaded, caption="Your Mood Picture", use_column_width=True)
    st.success("Nice photo! Looks like you're truly feeling it 😍")

# 💫 Footer
st.divider()
st.caption("Made with ❤️ in Streamlit | @SantoshAI")
