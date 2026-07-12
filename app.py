import streamlit as st
import google.generativeai as genai

genai.configure(api_key="AQ.Ab8RN6LzdkUHAkA6LeoXccqYMuukuhuPOdC4IfVZ-0Y8IO8ZVA")

model = genai.GenerativeModel("gemini-3.1-flash-lite")

st.set_page_config(page_title="AI Learning Buddy Deepika", page_icon="🤖")

st.title("🤖 AI Learning Buddy Deepika")

topic = st.text_input("Enter a Topic")

option = st.selectbox(
    "Choose Activity",
    [
        "Explain Concept",
        "Real-Life Example",
        "Generate Quiz",
        "Ask Anything"
    ]
)

if st.button("Generate"):
    if topic == "":
        st.warning("Please enter a topic.")
    else:
        if option == "Explain Concept":
            prompt = f"Explain {topic} in simple language for a beginner."
        elif option == "Real-Life Example":
            prompt = f"Give one simple real-life example of {topic}."
        elif option == "Generate Quiz":
            prompt = f"Create 5 MCQs on {topic} with answers."
        else:
            prompt = topic

        try:
            response = model.generate_content(prompt)
            st.write(response.text)
        except Exception as e:
            st.error(f"Error: {e}")
