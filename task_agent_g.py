# GEMINI API KEY agentic AI
import os
from google import genai
from dotenv import load_dotenv

# 1. Load your .env file
load_dotenv()

# 2. Setup the Client
# The new SDK automatically looks for 'GEMINI_API_KEY' in your environment
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def read_tasks(filepath):
    if not os.path.exists(filepath):
        return "No tasks found."
    with open(filepath, "r") as f:
        return f.read()

def summerize_tasks(tasks):
    prompt = f"""
    You are a smart task planning agent.
    Given a list of tasks, categorize them into 3 priority buckets:
    - High Priority
    - Medium Priority
    - Low Priority

    Tasks:
    {tasks}

    Return the response in this format:
    High Priority:
    - task 1
    
    Medium Priority:
    - task 1

    Low priority:
    - task 1
    """

    # We use 'gemini-2.5-flash' for the best free-tier performance in 2026
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text

if __name__ == "__main__":
    task_text = read_tasks("tasks.txt")
    
    if task_text != "No tasks found.":
        print("\n--- Connecting to Gemini 2.5 ---")
        summary = summerize_tasks(task_text)
        print("\n--- Task Summary ---")
        print(summary)
    else:
        print("Error: tasks.txt file not found!")