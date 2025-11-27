import os
import json
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from tools import create_file # Hum tool ko manually call karenge

# 1. Load Environment Variables
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("API Key not found in .env file.")

# 2. Initialize the Model (Llama 3.3 - Sabse Smart wala)
# Hum 'json_object' mode use kar rahe hain taaki wo bakwaas na kare.
llm = ChatGroq(
    temperature=0, 
    groq_api_key=api_key,
    model_name="llama-3.3-70b-versatile",
    model_kwargs={"response_format": {"type": "json_object"}} 
)

# 3. The System Prompt (Strict JSON Instructions)
system_prompt = """
You are 'Code-Karigar', an expert Developer.
Your task is to generate code files for a software project.

IMPORTANT: You must return ONLY a JSON object containing a list of files.
The format must be exactly like this:

{
    "files": [
        {
            "file_path": "ProjectName/index.html",
            "content": "<!DOCTYPE html>..."
        },
        {
            "file_path": "ProjectName/style.css",
            "content": "body { color: red; }"
        }
    ]
}

RULES:
1. Do NOT explain anything. Output ONLY valid JSON.
2. For web projects, include index.html, style.css, and script.js.
3. Ensure the JSON is valid and properly escaped.
"""

# 4. Execution Function
def run_project_builder(user_query: str):
    print(f"\n🚀 Project Launch: '{user_query}'")
    print("-----------------------------------")
    
    full_prompt = [
        ("system", system_prompt),
        ("human", user_query),
    ]
    
    print("🤖 Architecting the solution (Generating JSON)...")
    
    try:
        # AI se response lo
        response = llm.invoke(full_prompt)
        
        # AI ka text output (jo JSON string hai) usko Python Dictionary me convert karo
        try:
            data = json.loads(response.content)
        except json.JSONDecodeError:
            print("❌ Error: AI ne galat JSON diya. Raw output dekho:")
            print(response.content)
            return

        # Files ki list nikalo
        files = data.get("files", [])
        
        if not files:
            print("⚠️ AI ne koi file nahi banayi.")
            return
            
        print(f"🛠️  Blueprint ready! Creating {len(files)} files...")

        # Loop chalao aur files banao
        for file in files:
            path = file.get("file_path")
            code = file.get("content")
            
            print(f"  ➡️  Writing: {path}...")
            
            # Tools.py wala function manually call kar rahe hain
            result = create_file.invoke({"file_path": path, "content": code})
            print(f"     ✅ {result}")

        print("\n✨ Project Built Successfully! Check your folder.")
            
    except Exception as e:
        print(f"\n❌ Critical Error: {e}")

# 5. Run the Project
if __name__ == "__main__":
    query = "Create a fully functional Snake Game using HTML, CSS, and JavaScript with a modern dark theme."
    run_project_builder(query)