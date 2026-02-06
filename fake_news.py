import streamlit as st
import random
import datetime
import os
if not os.path.exists("headlines.txt"):
    open("headlines.txt","w").close()

# ----- DATA -----
data = {
    "Sports": {
        "subjects": ["Virat Kohli", "MS Dhoni", "Rohit Sharma", "a young cricketer", "Indian football team"],
        "actions": ["wins", "loses", "breaks", "celebrates", "announces", "creates"],
        "objects": ["World Cup", "a new record", "IPL trophy", "fitness challenge", "training camp"],
        "places": ["at Wankhede Stadium", "in Delhi", "during live match", "at Eden Gardens"]
    },

    "Politics": {
        "subjects": ["the Prime Minister", "Nirmala Sitharaman", "Rahul Gandhi", "a state minister", "the opposition leader"],
        "actions": ["announces", "cancels", "launches", "declares", "criticizes"],
        "objects": ["a new policy", "free electricity scheme", "tax reform", "election plan"],
        "places": ["inside Parliament", "in Delhi", "at press conference", "on live TV"]
    },

    "Bollywood": {
        "subjects": ["Shah Rukh Khan", "Salman Khan", "Deepika Padukone", "a famous director", "a TV actor"],
        "actions": ["launches", "dances with", "announces", "rejects", "celebrates"],
        "objects": ["a new movie", "a big budget project", "award show", "web series"],
        "places": ["in Mumbai", "at Film City", "on reality show", "during interview"]
    }
}

# ----- FUNCTIONS -----
def generate_headline(category):
    logic = data[category]

    subject = random.choice(logic["subjects"])
    action = random.choice(logic["actions"])

    if action in ["launches", "announces", "declares", "creates", "wins", "loses", "breaks"]:
        middle = random.choice(logic["objects"])
    else:
        middle = random.choice(logic["places"])

    emoji = random.choice(["🔥", "😱", "🚨", "😂", "🤯", "📢"])

    return f"BREAKING NEWS {emoji}: {subject} {action} {middle}"


def save_headline(text, category):
    with open("headlines.txt", "a", encoding="utf-8") as f:
        time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        f.write(f"[{time}] [{category}] {text}\n")


def load_headlines():
    if os.path.exists("headlines.txt"):
        with open("headlines.txt", "r", encoding="utf-8") as f:
            return f.readlines()
    return []


# ----- UI -----
# ----- UI -----
st.set_page_config(page_title="Fake News Generator", page_icon="📰")

st.title("📰 Fake Headline Generator")
st.markdown("Create fun, random news headlines!")

st.divider()

category = st.selectbox(
    "Select Category",
    ["Sports", "Politics", "Bollywood", "Any Random"]
)

# ---- SESSION STATE TO HOLD HEADLINE ----
if "headline" not in st.session_state:
    st.session_state.headline = ""

# GENERATE BUTTON
if st.button("Generate Headline 🚀"):

    if category == "Any Random":
        topic = random.choice(list(data.keys()))
    else:
        topic = category

    st.session_state.headline = generate_headline(topic)
    st.session_state.topic = topic


# SHOW GENERATED
if st.session_state.headline:
    st.success(st.session_state.headline)

    # SAVE BUTTON (OUTSIDE GENERATE LOGIC)
    if st.button("Save Headline 💾"):
        save_headline(st.session_state.headline, st.session_state.topic)
        st.toast("Saved Successfully!")


# ----- SHOW SAVED HEADLINES -----
st.divider()
st.subheader("📁 Saved Headlines History")

history = load_headlines()

if history:
    for h in reversed(history[-10:]):
        st.write("📰 " + h)
else:
    st.info("No headlines saved yet")
