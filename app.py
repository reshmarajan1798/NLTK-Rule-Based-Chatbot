
import streamlit as st
from nltk.chat.util import Chat, reflections

# Chatbot patterns and responses
pairs = [
    [r"(.*)my name is (.*)",
     ["Hello %2, How are you today?"]],

    [r"(.*)help(.*)",
     ["I can help you."]],

    [r"(.*)your name ?",
     ["My name is thecleverprogrammer, but you can call me Robot."]],

    [r"how are you (.*) ?",
     ["I'm doing very well", "I am great!"]],

    [r"sorry (.*)",
     ["It's alright", "It's OK, never mind."]],

    [r"i'm (.*) (good|well|okay|ok)",
     ["Nice to hear that", "Alright, great!"]],

    [r"(hi|hey|hello|hola|holla)(.*)",
     ["Hello!", "Hey there!"]],

    [r"what (.*) want ?",
     ["Make me an offer I can't refuse."]],

    [r"(.*)created(.*)",
     ["Prakash created me using Python's NLTK library."]],

    [r"(.*) (location|city) ?",
     ["Hyderabad, India"]],

    [r"(.*)raining in (.*)",
     ["No rain in the past 4 days here in %2",
      "In %2 there is a 50% chance of rain"]],

    [r"how (.*) health (.*)",
     ["Health is important, but I am a computer."]],

    [r"(.*)(sports|game|sport)(.*)",
     ["I'm a very big fan of Cricket."]],

    [r"who (.*) (Cricketer|Batsman)?",
     ["Virat Kohli"]],

    [r"quit",
     ["Bye for now. See you soon!"]],

    [r"(.*)",
     ["Our customer service will reach you."]]
]

# Page configuration
st.set_page_config(
    page_title="NLTK Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Initialize chatbot
if "chatbot" not in st.session_state:
    st.session_state.chatbot = Chat(pairs, reflections)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Header
st.title("🤖 NLTK Chatbot")
st.caption("Your personal rule-based chatbot powered by Python NLTK")

st.divider()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Type your message here...")

if user_input:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Get chatbot response
    response = st.session_state.chatbot.respond(user_input.lower())

    if response is None:
        response = "Sorry, I didn't understand that."

    # Display chatbot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()

# Sidebar
with st.sidebar:
    st.header("About")
    st.write(
        "This chatbot is developed using Python, "
        "NLTK and Streamlit."
    )

    st.write("**Features:**")
    st.write("- Greeting responses")
    st.write("- Name identification")
    st.write("- General conversation")
    st.write("- Sports-related responses")
    st.write("- Rule-based pattern matching")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.session_state.chatbot = Chat(pairs, reflections)
        st.rerun()
