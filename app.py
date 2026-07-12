

import streamlit as st
import google.generativeai as genai

# Configure Gemini
genai.configure(api_key="ap_key")

model = genai.GenerativeModel("gemini-2.0-flash")

st.set_page_config(
    page_title="AI Learning Buddy",
    page_icon="🎓"
)

st.title("🎓 AI Learning Buddy")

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

    if topic.strip() == "":
        st.warning("Please enter a topic.")

    else:

        if option == "Explain Concept":
            prompt = f"Explain {topic} in simple language for beginners."

        elif option == "Real-Life Example":
            prompt = f"Give one simple real-life example of {topic}."

        elif option == "Generate Quiz":
            prompt = f"Create 5 multiple-choice questions about {topic} with answers."

        else:
            prompt = topic

        try:
            response = model.generate_content(prompt)
            st.subheader("Response")
            st.write(response.text)
        except Exception as e:
            st.error(f"Error: {e}")

   