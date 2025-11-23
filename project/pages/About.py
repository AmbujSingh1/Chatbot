import streamlit as st
# about creating a chatbot
st.title("About Chatbot")

st.write("""
    This application is a simple chatbot built using Streamlit and OpenAI's GPT-3.5-turbo model. 
    It allows users to interact with the chatbot by sending messages and receiving responses in real-time.
    
    **Features:**
    - User-friendly interface for chatting
    - Real-time message exchange
    - Utilizes OpenAI's powerful language model for generating responses
    
    **Technologies Used:**
    - Streamlit for the web interface
    - OpenAI API for natural language processing
    
    **How to Use:**
    1. Enter your message in the input box.
    2. Click the "Send" button to receive a response from the chatbot.
    
    **Note:** Make sure to set your OpenAI API key in the environment variables for the application to work properly.
    
    Enjoy chatting!
    """)
import streamlit as st

st.title("About Chatbot")
st.image("download.jpeg", caption="Your AI Chatbot", use_column_width=True)

st.markdown("""
## 🤖 What is this Chatbot?

This application is a simple chatbot built using Streamlit and OpenAI's GPT-3.5-turbo model.  
It allows users to interact with the chatbot by sending messages and receiving responses in real-time.

---

### 🌟 **Features**
- User-friendly interface for chatting
- Real-time message exchange
- Utilizes OpenAI's powerful language model for generating responses
- Secure and private conversations
- Fun facts and interactive UI elements

---

### 🛠️ **Technologies Used**
- **Streamlit** for the web interface
- **OpenAI API** for natural language processing
- **Python** for backend logic

---

### 🚀 **How to Use**
1. Enter your message in the input box.
2. Click the "Send" button to receive a response from the chatbot.
3. Explore the sidebar for navigation to Chat and Home pages.

---

### 🔒 **Privacy & Security**
- Your conversations are not stored.
- No personal data is collected.

---

### 💡 **Why Use This Chatbot?**
- Get instant answers to your questions.
- Learn fun AI facts.
- Experience the power of modern AI.

---

### 🎉 **Fun AI Fact**
""")
import random
ai_facts = [
    "AI can compose music and create art.",
    "Chatbots are used by millions of businesses worldwide.",
    "AI can help detect fraud in banking.",
    "GPT models can summarize long articles in seconds.",
    "AI is revolutionizing healthcare and education."
]
st.info(f"🤖 {random.choice(ai_facts)}")

st.markdown("""
---

### 📈 **Development Roadmap**
- Add voice chat support
- Integrate more AI models
- Enhance UI with themes and animations
- Collect anonymous feedback for improvements

---

### 💬 **Feedback**
We value your feedback!  
Please share your thoughts or suggestions below:
""")
feedback = st.text_area("Your feedback")
if st.button("Submit Feedback"):
    st.success("Thank you for your feedback!")

st.markdown("""
---

### 📧 **Contact**
For queries or collaboration, email: ambuj.singh@email.com

---

### 🔗 **Links**
- [GitHub Repository](https://github.com/yourusername)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [OpenAI API Docs](https://platform.openai.com/docs)

---

© 2024 Chatbot Application | Developed by Ambuj Singh
""")