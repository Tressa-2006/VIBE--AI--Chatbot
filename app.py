import streamlit as st
from src.mood_detection import predict_mood
from src.recommendation import recommend

st.set_page_config(page_title="VIBE | Music for your mood", page_icon="🎧", layout="centered")

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg, #F9AEE9 0%, #241337 55%, #102a35 100%); color: #fff;}
h1, h2, h3, p, label {color: #fff !important;}
.vibe-subtitle {color: #d9c9ed; font-size: 1.05rem;}
div[data-testid="stChatMessage"] {background: rgba(255,255,255,.08); border-radius: 16px; padding: 12px;}
.stButton>button {border-radius: 22px; border: 1px solid #d7a8ff; background: #8b55b8; color: white;}
</style>
""", unsafe_allow_html=True)

#here i established what the background is

st.title("🎧 VIBE")
st.markdown('<p class="vibe-subtitle">Music that meets you where you are.</p>', unsafe_allow_html=True)
st.write("Tell VIBE how you're feeling. It will estimate the mood expressed in your message and suggest tracks to match.")
st.caption("Your message is analysed by a locally trained text-classification model. It does not know your true feelings.")

#first message to get the user to tell it how they feeling
#come back to edit here^^^^


with st.sidebar:
    st.header("Personalise your mix")
    genre = st.selectbox("Choose a genre", ["Any genre", "R&B", "Hip-hop", "Pop", "Afrobeats", "Dance"])
    artist = st.text_input("Favourite artist (optional)")
    energy = st.select_slider("Energy level", options=["Any energy", "1", "2", "3", "4", "5"], value="Any energy")
    st.divider()
    st.caption("Find your VIBE!")

    #user can pick genres, might add more genres.

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hey! 🩷 What's your mood today? You can tell me in your own words."}
    ]
if "last_mood" not in st.session_state:
    st.session_state.last_mood = None

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Tell me how you're feeling...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    mood, confidence = predict_mood(prompt)
    st.session_state.last_mood = mood
    st.session_state.messages.append({
        "role": "assistant",
        "content": f"I read the mood in your message as **{mood.lower()}** (model confidence: **{confidence:.0%}**). Does that feel right? You can correct me below."
    })
    with st.chat_message("assistant"):
        st.markdown(st.session_state.messages[-1]["content"])
    st.rerun()

if st.session_state.last_mood:
    st.divider()
    st.subheader("Does this mood feel right?")
    chosen_mood = st.radio("You can change the mood before I choose songs:", 
                           ["Happy", "Sad", "Calm", "Energetic", "Angry", "Anxious"],
                           index=["Happy", "Sad", "Calm", "Energetic", "Angry", "Anxious"].index(st.session_state.last_mood),
                           horizontal=True, label_visibility="collapsed")
    if st.button("🎶 Find my VIBE", use_container_width=True):
        results = recommend(chosen_mood, genre, artist, energy)
        st.subheader(f"Your {chosen_mood.lower()} mix")
        for item in results:
            st.markdown(f"**{item['song']}** — {item['artist']}  ")
            st.caption(f"{item['genre']} · {item['mood']} · Energy {item['energy']}/5")
            st.markdown(f"[Find this track]({item['link']})")
        st.session_state.messages.append({"role": "assistant", "content": f"Here are some tracks for your **{chosen_mood.lower()}** mood. You can change your preferences and press Find my VIBE again!"})


# -------------------------------
# VIBE USER FEEDBACK SECTION
# -------------------------------

import csv
from pathlib import Path
from datetime import datetime

st.divider()

st.header("🩷 Help us improve VIBE")
st.write("We'd love to hear what you think about your music recommendations!")

with st.form("vibe_feedback_form"):
    rating = st.select_slider(
        "How would you rate your experience?",
        options=[1, 2, 3, 4, 5],
        value=4
    )

    relevance = st.radio(
        "Did the songs match your mood?",
        ["Yes, definitely", "Mostly", "Not really"]
    )

    comments = st.text_area(
        "What did you like or what could we improve?",
        placeholder="Share your thoughts..."
    )

    submitted = st.form_submit_button("Submit feedback 🩷")

    if submitted:
        feedback_file = Path(__file__).resolve().parent / "data" / "feedback.csv"

        file_exists = feedback_file.exists()

        with open(feedback_file, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "date",
                    "rating",
                    "relevance",
                    "comments"
                ])

            writer.writerow([
                datetime.now().isoformat(timespec="seconds"),
                rating,
                relevance,
                comments
            ])

        st.success("Thank you! Your feedback has been saved 🩷")
