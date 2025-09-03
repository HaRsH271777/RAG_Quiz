# backend/test_gemini_api.py
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Ensure this path correctly points to your .env file in the root
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("Error: GEMINI_API_KEY not found in .env file.")
    exit()

try:
    genai.configure(api_key=GEMINI_API_KEY)
    print("Gemini API configured successfully with key (first few chars):", GEMINI_API_KEY[:5] + "...")

    # Test listing models (this verifies API key validity)
    print("\n--- Listing available Gemini models (to test API key) ---")
    models_found = False
    for m in genai.list_models():
        if "generateContent" in m.supported_generation_methods:
            print(f"  Found model: {m.name} (supports generateContent)")
            models_found = True
    if not models_found:
        print("No models found that support generateContent. Check API key permissions or region.")
    print("--- End model list ---")

    # Test a simple content generation
    print("\n--- Testing simple content generation with gemini-1.0-pro ---")
    model = genai.GenerativeModel('gemini-1.0-pro') # Try a stable, general model
    response = model.generate_content("What is the capital of France?")
    print("Gemini Response:", response.text)
    print("--- End simple generation test ---")

except Exception as e:
    print(f"\nAn error occurred during Gemini API test: {e}")
    # Print full error details for deeper debugging
    import traceback
    traceback.print_exc()