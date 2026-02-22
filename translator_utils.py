import os
import json
from dotenv import load_dotenv
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

class GeminiTranslator:
    """Handles translation using Google's Gemini API"""
    
    def __init__(self, config_path="config.json"):
        self.api_key = None
        self.model_name = "gemini-1.5-pro"
        self.temperature = 0.3
        self.llm = None
        
        # Load configuration
        self._load_config(config_path)
        self._initialize_model()
    
    def _load_config(self, config_path):
        """Load configuration from file or environment"""
        # Try config.json
        try:
            if os.path.exists(config_path):
                with open(config_path, 'r') as f:
                    config = json.load(f)
                    self.api_key = config.get("GEMINI_API_KEY")
                    self.model_name = config.get("MODEL_NAME", self.model_name)
                    self.temperature = config.get("TEMPERATURE", self.temperature)
        except:
            pass
        
        # Try environment variable
        if not self.api_key:
            self.api_key = os.getenv("GEMINI_API_KEY")
        
        # Try Streamlit secrets
        if not self.api_key:
            try:
                self.api_key = st.secrets["GEMINI_API_KEY"]
            except:
                pass
        
        if not self.api_key:
            raise ValueError("No Gemini API key found. Please set it in config.json or .env")
    
    def _initialize_model(self):
        """Initialize the Gemini model"""
        os.environ["GOOGLE_API_KEY"] = self.api_key
        self.llm = ChatGoogleGenerativeAI(
            model=self.model_name,
            temperature=self.temperature,
            google_api_key=self.api_key
        )
    
    def translate(self, input_language, output_language, input_text):
        """Translate text"""
        if not input_text.strip():
            return "Please enter some text to translate."
        
        try:
            prompt = ChatPromptTemplate.from_messages([
                ("system", f"You are a translator. Translate {input_language} to {output_language}. Only output the translation, nothing else."),
                ("human", "{input}")
            ])
            
            chain = prompt | self.llm
            response = chain.invoke({"input": input_text})
            return response.content.strip()
            
        except Exception as e:
            return f"Translation error: {str(e)}"

# Singleton instance
_translator = None

def get_translator():
    """Get translator instance"""
    global _translator
    if _translator is None:
        _translator = GeminiTranslator()
    return _translator

def translate(input_language, output_language, input_text):
    """Convenience function to translate text"""
    translator = get_translator()
    return translator.translate(input_language, output_language, input_text)