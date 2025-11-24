import streamlit as st
from openai import OpenAI

# 1. Page Configuration
st.set_page_config(page_title="Family Translator", page_icon="🧹")
st.title("🧹 Housekeeper Translator")

# 2. Get the Key from the Vault (Secrets)
try:
    api_key = st.secrets["OPENAI_API_KEY"]
except:
    st.error("No API key found in Secrets! Please add it in Streamlit Settings.")
    st.stop()

client = OpenAI(api_key=api_key)

# 3. Tabs
tab1, tab2 = st.tabs(["Spanish ➡️ English", "English ➡️ Spanish"])

# --- SPANISH TO ENGLISH ---
with tab1:
    st.subheader("Incoming Message")
    spanish_input = st.text_area("Paste her message here:", height=150, placeholder="Hola senor no pdo ir...")
    
    if st.button("Translate to English"):
        if spanish_input:
            with st.spinner("Translating..."):
                try:
                    response = client.chat.completions.create(
                        model="gpt-4o",
                        messages=[
                            {"role": "system", "content": "You are a translator for informal Spanish texts. Detect phonetic spelling, cleaning context, and slang. Translate to clear English. Bold key info like dates/supplies."},
                            {"role": "user", "content": spanish_input}
                        ]
                    )
                    st.success(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"Error: {e}")

# --- ENGLISH TO SPANISH ---
with tab2:
    st.subheader("Your Reply")
    english_input = st.text_area("Type your message:", height=150, placeholder="Can you come on Friday?")
    
    if st.button("Translate to Spanish"):
        if english_input:
            with st.spinner("Translating..."):
                try:
                    response = client.chat.completions.create(
                        model="gpt-4o",
                        messages=[
                            {"role": "system", "content": "Translate to polite, clear Spanish suitable for a housekeeper. Use 'Usted' (formal) but friendly tone."},
                            {"role": "user", "content": english_input}
                        ]
                    )
                    st.info(response.choices[0].message.content)
                    st.caption("Copy and paste this into your text app.")
                except Exception as e:
                    st.error(f"Error: {e}")
