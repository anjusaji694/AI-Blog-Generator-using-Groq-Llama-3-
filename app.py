from groq import Groq
import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Get the API key
api_key = os.getenv("GROQ_API_KEY")



#  Initialize Groq client
client = Groq(api_key=api_key)

# Streamlit UI setup
st.set_page_config(page_title="AI Blog Generator", layout="centered")
st.title(" AI Blog Generator using Groq (Llama 3)")
st.write("Generate professional, engaging blog posts using **Llama 3** from Groq!")

# User input
topic = st.text_input("Enter a topic for your blog:")

#  Generate blog when button clicked
if st.button("Generate Blog"):
    if not topic.strip():
        st.warning(" Please enter a topic first.")
    else:
        with st.spinner(" Generating your blog... Please wait."):
            try:
                #  Generate response from Groq model
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",  
                    messages=[
                        {"role": "system", "content": "You are a creative and professional blog writer."},
                        {"role": "user", "content": f"Write a detailed, SEO-friendly, and engaging blog post about '{topic}'. Include headings, examples, and a conclusion."},
                    ],
                    temperature=0.8,
                    max_tokens=800
                )

                blog = response.choices[0].message.content

                #  Display generated blog
                st.success(" Blog Generated Successfully!")
                st.markdown(blog)

                #  Option to download
                st.download_button(
                    label=" Download Blog",
                    data=blog,
                    file_name=f"{topic.replace(' ', '_')}_blog.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f" Error: {str(e)}")
