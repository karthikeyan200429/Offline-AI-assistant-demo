import os
import difflib
import random
import datetime
from flask import Flask, render_template, request, jsonify
from bot_logic import INTENTS, normalize_text, speak

app = Flask(__name__)

    for intent in INTENTS.values():
        for q in intent["queries"]:
            q_tokens = set(q.split())
            if not q_tokens: continue
            score = len(user_tokens & q_tokens) / len(q_tokens)

            if score >= 0.7:
                response = random.choice(intent["responses"])
                if response == "TIME_DYNAMIC":
                    return f"The current time is {datetime.datetime.now().strftime('%I:%M %p')}"
                if response == "DATE_DYNAMIC":
                    return f"Today is {datetime.datetime.now().strftime('%B %d, %Y')}"
                if response == "EXIT": return "EXIT"
              

    return "I understood you, but I do not have a programmed response for that yet."

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    if not user_message:
        return jsonify({'response': 'Please say something.'})

    bot_response = get_response_text(user_message)
    
    # Optional: trigger server-side speech if running locally
    # speak(bot_response) 
    
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True)
