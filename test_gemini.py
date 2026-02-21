"""
Quick test to verify Gemini integration works
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Test Gemini connection
try:
    print("Testing Gemini API connection...")
    
    api_key = os.getenv("GOOGLE_API_KEY")
    model_name = os.getenv("MODEL_NAME", "gemini-pro")
    
    print(f"API Key: {api_key[:20]}...")
    print(f"Model: {model_name}")
    
    llm = ChatGoogleGenerativeAI(
        model=model_name,
        temperature=0.3,
        google_api_key=api_key
    )
    
    print("\n✅ LLM initialized successfully!")
    
    # Test a simple query
    print("\nTesting with a simple query...")
    response = llm.invoke("Say 'Hello, I am working!' in one sentence.")
    print(f"\n✅ Response: {response.content}")
    
    print("\n🎉 Gemini integration is working perfectly!")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
