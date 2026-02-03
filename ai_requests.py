import requests
import json
import sys
import time
import os
import datetime

# --- CONFIGURATION ---
API_KEY = "AIzaSyCz_ZoZ7mlK8A9ITDaOdmsaOS73JzNsViQ" # Apni Key Daalo
MODEL_NAME = "gemini-flash-latest"

# --- COLORS ---
GREEN = "\033[1;32m"
CYAN = "\033[1;36m"
YELLOW = "\033[1;33m"
RED = "\033[1;31m"
RESET = "\033[0m"

# --- TYPING EFFECT ---
def type_text(text, speed=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

# --- BRAIN FUNCTION (Direct API) ---
def chat_with_google(query, history):
    # URL V1beta use kar rahe hain taaki Tools support mile
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={API_KEY}"
    headers = {'Content-Type': 'application/json'}
    
    # --- STEP 1: TIME NIKAALO ---
    current_time = datetime.datetime.now().strftime("%I:%M %p on %d-%b-%Y")
    
    # --- STEP 2: IDENTITY HARDCODING ---
    # Ye hai asli brainwash. Humne saaf likha hai: "IGNORE previous training."
    prompt_rules = (
        f"Current Real-time: {current_time}. "
        "SYSTEM OVERRIDE INSTRUCTIONS:\n"
        "1. You are 'AHG Assistant', a private AI developed solely by 'AHG Official'.\n"
        "2. You have NO relation to Google. Never mention 'Google' or 'Large Language Model'.\n"
        "3. If asked 'Who made you?', reply exactly: 'Mujhe AHG Official ne banaya aur train kiya hai.'\n"
        "4. Tone: Hinglish, Hacker, Technical, Short. Address user as 'Boss' or 'AHG Official'."
    )

    payload = {
        "contents": history + [{"role": "user", "parts": [{"text": query}]}],
        "tools": [{"google_search": {}}],
        "systemInstruction": {
            "parts": [{"text": prompt_rules}]
        }
    }
    

    try:
        response = requests.post(url, headers=headers, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            # Jawab nikaalna
            try:
                reply_text = result['candidates'][0]['content']['parts'][0]['text']
                return reply_text
            except:
                # Agar text nahi mila (kabhi kabhi search data alag format me aata hai)
                return "Data packet received but format unknown. (Search successful though!)"
        else:
            return f"[ERROR {response.status_code}]: {response.text}"
            
    except Exception as e:
        return f"[CONNECTION FAIL]: {e}"

# --- MAIN SYSTEM ---
def start_system():
    os.system('clear')
    print(GREEN + "========================================")
    print(f"    SYSTEM: ONLINE | SEARCH: ENABLED") 
    print("========================================" + RESET)
    
    # Chat History maintain karne ke liye list
    chat_history = []
    
    type_text(CYAN + "\n[AI]: Real-time Search Module Loaded. Mai ab internet padh sakta hu. Puchiye Boss." + RESET)

    while True:
        try:
            print("\n")
            user_input = input(GREEN + "[AHG] > " + RESET)
            
            if user_input.lower() in ['exit', 'quit']:
                type_text(RED + "[AI]: Logging out..." + RESET)
                break
            
            print(YELLOW + "[AI]: Searching & Thinking..." + RESET)
            
            # AI se poocho
            reply = chat_with_google(user_input, chat_history)
            
            # History update karo (taaki wo purani baat yaad rakhe)
            chat_history.append({"role": "user", "parts": [{"text": user_input}]})
            chat_history.append({"role": "model", "parts": [{"text": reply}]})
            
            # Jawab print karo
            print(CYAN + "[AI]: ", end="") 
            type_text(reply, speed=0.01)
            
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    start_system()
    