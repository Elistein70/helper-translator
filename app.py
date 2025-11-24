import streamlit as st
from openai import OpenAI
import base64

# 1. Page Configuration
st.set_page_config(page_title="Family Translator", page_icon="🧹")
st.title("🧹 Housekeeper Translator")

# 2. Get the Key from the Vault
try:
    api_key = st.secrets["OPENAI_API_KEY"]
except:
    st.error("No API key found! Please add it in Streamlit Settings > Secrets.")
    st.stop()

client = OpenAI(api_key=api_key)

# --- HELPER FUNCTION: Encode Image ---
def encode_image(uploaded_file):
    if uploaded_file is not None:
        return base64.b64encode(uploaded_file.getvalue()).decode('utf-8')
    return None

# 3. Tabs
tab1, tab2 = st.tabs(["Spanish ➡️ English", "English ➡️ Spanish"])

# --- TAB 1: SPANISH TO ENGLISH (Now with Vision!) ---
with tab1:
    st.subheader("Incoming Message")
    
    # Text Input
    spanish_text = st.text_area("Paste her text here (optional):", height=100, placeholder="Hola senor...")
    
    # Image Input
    uploaded_image = st.file_uploader("Or upload a screenshot / photo:", type=["jpg", "png", "jpeg"])
    
    if st.button("Translate to English"):
        if not spanish_text and not uploaded_image:
            st.warning("Please provide text or an image.")
        else:
            with st.spinner("Analyzing..."):
                try:
                    # Prepare the content for OpenAI
                    user_content = []
                    
                    # Add text if it exists
                    if spanish_text:
                        user_content.append({"type": "text", "text": spanish_text})
                    
                    # Add image if it exists
                    if uploaded_image:
                        base64_image = encode_image(uploaded_image)
                        user_content.append({
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                        })
                        # Add a hint to the AI about the image
                        user_content.append({"type": "text", "text": "There is an image attached. If it is a screenshot of a text, translate it. If it is a photo of an object (like a cleaning supply), explain what it is and what she might need."})

                    # Call OpenAI
                    response = client.chat.completions.create(
                        model="gpt-4o",
                        messages=[
                            {
                                "role": "system", 
                                "content": "You are a translator for a housekeeper. \n"
                                           "1. If the user provides a SCREENSHOT of a conversation, transcribe the Spanish text and translate it to English. \n"
                                           "2. If the user provides a PHOTO OF AN OBJECT, identify it and explain context (e.g., 'She took a photo of Bleach, implying she needs more'). \n"
                                           "3. If text is provided, translate it accounting for slang and phonetic spelling."
                            },
                            {"role": "user", "content": user_content}
                        ]
                    )
                    st.success(response.choices[0].message.content)
                    
                    # Show the image for reference
                    if uploaded_image:
                        st.image(uploaded_image, caption="Uploaded Image", use_container_width=True)
                        
                except Exception as e:
                    st.error(f"Error: {e}")

# --- TAB 2: ENGLISH TO SPANISH (Same as before) ---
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
