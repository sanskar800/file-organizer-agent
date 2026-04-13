import os
import google.generativeai as genai
from dotenv import load_dotenv
import tools  

# 1. Setup
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Missing API Key")

genai.configure(api_key=api_key)

# 2. Config
model = genai.GenerativeModel(
    model_name='gemini-2.0-flash',
    tools=[tools.list_files, tools.create_directory, tools.move_file]
)

# 3. Agent Loop
def run_agent(user_prompt):
    print(f"Task: {user_prompt}")
    
    # Enable automatic tool execution
    chat = model.start_chat(enable_automatic_function_calling=True)
    response = chat.send_message(user_prompt)
    
    print(f"\nResult: {response.text}")

if __name__ == "__main__":
    task = "Look inside 'messy_folder'. Organize files by extension into folders (Images, Documents, etc)."
    run_agent(task)
