import streamlit as st
#creating a home page
st.title("Chatbot Application")
st.write("""
    This is a simple chatbot application built using Streamlit and OpenAI's GPT-3.5-turbo model.
    You can interact with the chatbot by sending messages and receiving responses in real-time.
    Navigate to the "Chat" page to start chatting with the bot.
    For more information about the application, visit the "About" page.
    """)
# add an image
st.image("download.jpeg")
st.write("Developed by Ambuj Singh")
st.markdown("---")
st.markdown("© 2024 Chatbot Application")
st.markdown("Follow me on GitHub")
# ...existing code...

# Add animated balloons
st.balloons()

# Add a sidebar with navigation links
st.sidebar.title("Navigation")
st.sidebar.markdown("[Chat](./chat1.py)")
st.sidebar.markdown("[About](./about.py)")

# Add a fun emoji and welcome message
st.markdown("👋 **Welcome to your AI Chatbot!**")

# Add a colored info box
st.info("Ready to chat? Go to the Chat page and start a conversation!")

# Add a button to open your GitHub profile
if st.button("Visit my GitHub"):
    st.markdown("[GitHub Profile](https://github.com/yourusername)")

# ...existing code...
# ...existing code...

# Add a FAQ section
with st.expander("❓ Frequently Asked Questions"):
    st.write("""
    **Q: What is this chatbot for?**  
    A: It's designed to answer your questions and assist you in real-time.

    **Q: Which AI model powers this chatbot?**  
    A: It uses OpenAI's GPT-3.5-turbo model.

    **Q: Is my data safe?**  
    A: Yes, your conversations are not stored.

    **Q: How do I start chatting?**  
    A: Go to the Chat page using the sidebar!
    """)

# Add a feedback form
st.markdown("### 💬 Feedback")
feedback = st.text_area("Let us know your thoughts or suggestions!")
if st.button("Submit Feedback"):
    st.success("Thank you for your feedback!")

# Add a fun random AI fact
import random
ai_facts = [
    "AI can help doctors diagnose diseases faster.",
    "GPT models can write poetry and stories.",
    "AI is used in self-driving cars.",
    "Chatbots can improve customer service.",
    "AI can translate languages instantly."
]
st.info(f"🤖 AI Fact: {random.choice(ai_facts)}")

# Add a progress bar for fun
import time
st.markdown("### Loading cool features...")
my_bar = st.progress(0)
for percent_complete in range(1, 101, 20):
    time.sleep(0.05)
    my_bar.progress(percent_complete)
st.success("Features loaded!")

# Add a contact section
st.markdown("### 📧 Contact")
st.write("For queries, email: ambuj.singh@email.com")

# ...existing code...