import requests
import os
from dotenv import load_dotenv

# Load your API key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

print("🔍 Asking Google for available models...")
url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
response = requests.get(url)

if response.status_code == 200:
    models = response.json().get('models', [])
    print("\n✅ Your API key has access to these exact model names:")
    for m in models:
        # We only want models that can generate text (generateContent)
        if 'generateContent' in m.get('supportedGenerationMethods', []):
            # Print the clean name (removing the "models/" prefix)
            print(f" -> {m['name'].replace('models/', '')}")
else:
    print(f"\n❌ API Key Error: {response.status_code}")
    print(response.text)