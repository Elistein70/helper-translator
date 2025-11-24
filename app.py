import streamlit as st
from openai import OpenAI

# Page setup
st.set_page_config(page_title="Translator", page_icon="🧹")
st.title("🧹 My Translator App")

# Password protection (API Key)
with st.sidebar:
    st.markdown("### 🔐 Setup")
    api_key = st.text_input("Paste your OpenAI API Key here:", type="password")
    st.markdown("*(This key is not saved permanently for security)*")

if not api_key:
    st.info("⬅️ Please paste your OpenAI API key in the sidebar to start.")
    st.stop()

client = OpenAI(api_key=api_key)

# Tabs
tab1, tab2 = st.tabs(["Spanish to English", "English to Spanish"])

# TAB 1: Spanish -> English
with tab1:
    st.subheader("Translating Her Text")
    spanish_text = st.text_area("Paste the message here:", height=100)
    
    if st.button("Translate to English"):
        if not spanish_text:
            st.warning("Please paste some text first.")
        else:
            with st.spinner("Thinking..."):
                try:
                    response = client.chat.completions.create(
                        model="gpt-4o",
                        messages=[
                            {"role": "system", "content": "You are a translator for informal, phonetic Spanish text messages from a housekeeper. Translate to clear English. If there are dates, times, or supplies mentioned, BOLD them."},
                            {"role": "user", "content": spanish_text}
                        ]
                    )
                    st.success(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"An error occurred: {e}")

# TAB 2: English -> Spanish
with tab2:
    st.subheader("Drafting Your Reply")
    english_text = st.text_input("Type what you want to say:")
    
    if st.button("Translate to Spanish"):
        if not english_text:
            st.warning("Please type a message first.")
        else:
            with st.spinner("Thinking..."):
                try:
                    response = client.chat.completions.create(
                        model="gpt-4o",
                        messages=[
                            {"role": "system", "content": "Translate this English text to polite, friendly Spanish suitable for a cleaning lady. Use 'Usted' (formal) but keep it warm."},
                            {"role": "user", "content": english_text}
                        ]
                    )
                    st.info(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"An error occurred: {e}")
