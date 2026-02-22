import streamlit as st
import time
from translator_utils import translate, get_translator

# Page config
st.set_page_config(
    page_title="Translator.AI",
    layout="centered"
)

# Title
st.title("Translator App")

# Check API key
try:
    translator = get_translator()
    st.success("Connected to Gemini API")
except Exception as e:
    st.error(f"❌ API Error: {str(e)}")
    st.info("Please set your Gemini API key in config.json or .env file")
    st.stop()

# Language lists
all_languages = [
    "English", "French", "German", "Latin", "Spanish", 
    "Hindi", "Tamil", "Telugu", "Marathi"
]

# Language selection
col1, col2 = st.columns(2)

with col1:
    input_language = st.selectbox(
        "Input Language",
        options=all_languages,
        index=0
    )

with col2:
    # Filter out input language from output options
    output_options = [lang for lang in all_languages if lang != input_language]
    output_language = st.selectbox(
        "Output Language",
        options=output_options,
        index=0 if output_options else 0
    )

# Input text
input_text = st.text_area(
    "Enter text to translate",
    height=150,
    placeholder="Type or paste your text here..."
)

# Character count
if input_text:
    st.caption(f"Characters: {len(input_text)}")

# Translate button
if st.button("Translate", type="primary", use_container_width=True):
    if not input_text.strip():
        st.warning("Please enter some text to translate.")
    else:
        with st.spinner("Translating..."):
            time.sleep(0.5)  # Small delay for UX
            translated_text = translate(input_language, output_language, input_text)
        
        # Show result
        st.subheader("Translation Result")
        st.info(translated_text)

# Sidebar with simple info
with st.sidebar:
    st.header("ℹ️ Info")
    st.write("Powered by Google Gemini AI")
    st.write("---")
    st.subheader("Supported Languages")
    for lang in all_languages:
        st.write(f"- {lang}")
    
    st.write("---")
    st.caption("Made with Streamlit")

# Simple tips
with st.expander("💡 Tips"):
    st.write("""
    - Select input and output languages
    - Enter text to translate
    - Click Translate button
    - Copy the result manually
    """)