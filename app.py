
import os
import streamlit as st
from groq import Groq

# Easy settings: change these whenever you want
APP_TITLE = "My AI Assistant"
MODEL = "openai/gpt-oss-20b"

st.set_page_config(page_title=APP_TITLE, page_icon="🤖")

st.title("🤖 " + APP_TITLE)
st.write("Your personal AI assistant. Choose a task and enter your text.")

# Select the task
task = st.selectbox(
    "Choose what you want AI to do:",
    ["Summarize", "Translate to Hindi", "Write"]
)

# Text input
user_text = st.text_area(
    "Enter your text here:",
    placeholder="Type or paste your text here...",
    height=180
)

# Go button
if st.button("Go"):
    if not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            st.error(
                "Groq API key is missing. Please add GROQ_API_KEY "
                "in your Render environment settings."
            )
        else:
            if task == "Summarize":
                instruction = "Summarize the following text in simple English."

            elif task == "Translate to Hindi":
                instruction = "Translate the following text into Hindi."

            else:
                instruction = (
                    "Write a clear, professional and well-structured "
                    "message or email based on the following text."
                )

            try:
                client = Groq(api_key=api_key)

                with st.spinner("AI is working. Please wait..."):
                    response = client.chat.completions.create(
                        model=MODEL,
                        messages=[
                            {
                                "role": "system",
                                "content": instruction
                            },
                            {
                                "role": "user",
                                "content": user_text
                            }
                        ],
                        temperature=0.5
                    )

                st.subheader("AI Answer")
                st.write(response.choices[0].message.content)

            except Exception:
                st.error(
                    "Sorry, the AI could not process your request. "
                    "Please try again."
                )
