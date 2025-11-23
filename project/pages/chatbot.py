import streamlit as st
import google.generativeai as genai
import time
#configure gemini
genai.configure(api_key='AIzaSyDVD3JibReyyXMjRLdXpzfT8Kg_pu5kajE')
model=genai.GenerativeModel('gemini-2.5-flash-lite')
st.title('Multi-Domain Chatbot 🤖')
#domain options
domains={
    "Education":"You are an Assistant that only answers questions related to Education.(Python ,Programming ,Studytips ,Learning Methods ,Etc)",
    "Medical":"You are an Assistant that only answers questions related to Medical.(Diseases, Symptoms, Treatments, Medications,Etc)",
    "Travel":"You are an Assistant that only answers questions related to Travel.(Places to Visit ,Best Foods ,Best Hotels ,Destination ,Etc)",
    "Fitness Coach":"You are an Assistant that only answers questions related to fitness.(Workout Routines ,Diet Plans ,Exercises ,Health Tips ,Etc)"
}
selected_domain=st.selectbox("Select your domain",list(domains.keys()))

if "messages" not in st.session_state:
    st.session_state.messages=[]

for role, text in st.session_state.messages:
    if role=="user":
        st.markdown(f"<div style='text-align:right; background:#DCF8C6; padding:8px; margin:5px; border-radius:10px; display:inline-block;'><b>You:</b> {text}</div>",unsafe_allow_html=True)
    else:
        st.markdown(f"<div style='text-align:left; background:#F1F0F0; padding:8px; margin:5px; border-radius:10px; display:inline-block;'><b>Bot:</b> {text}</div>",unsafe_allow_html=True)
#user input
user_input=st.chat_input(f"Ask your {selected_domain} related questions")

if user_input:
    st.session_state.messages.append(("user", user_input))

    with st.spinner("Bot is typing..."):
        # Create domain-specific prompt
        prompt = f"""
        {domains[selected_domain]}
        
        If the user asks something unrelated to {selected_domain}, 
        politely decline by saying:
        'Sorry, I can only answer {selected_domain}-related questions.'

        User Question: {user_input}
        """

        response = model.generate_content(prompt)
        bot_reply = response.text

        # Typing animation
        placeholder = st.empty()
        reply_text = ""
        for char in bot_reply:
            reply_text += char
            placeholder.markdown(
                f"<div style='text-align:left; background:#F1F0F0; padding:8px; margin:5px; border-radius:10px; display:inline-block;'><b>Bot:</b> {reply_text}</div>",
                unsafe_allow_html=True
            )
            time.sleep(0.02)

        st.session_state.messages.append(("bot", bot_reply))
        st.rerun()





