import datetime
import subprocess
import random
import difflib

# ==================================================
# WINDOWS NATIVE TEXT TO SPEECH (STABLE)
# ==================================================
def speak(text):
    print("🤖 Make Robot:", text)
    clean_text = text.replace('"', "'")
    ps = f'''
    Add-Type -AssemblyName System.Speech;
    $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer;
    $speak.Speak("{clean_text}");
    '''
    subprocess.run(["powershell", "-Command", ps])

# ==================================================
# TEXT NORMALIZATION
# ==================================================
def normalize_text(text):
    replacements = {
        "r": "are", "u": "you", "ur": "your", "whats": "what is",
        "it's": "it is", "im": "i am", "dont": "do not", "cant": "cannot",
        "wanna": "want to", "gonna": "going to", "thx": "thanks", "ty": "thank you",
        "tq": "thank you", "k": "ok", "cool": "okay"
    }
    words = text.lower().split()
    normalized = [replacements.get(w, w) for w in words]
    return " ".join(normalized)

# ==================================================
# CLEANED DATASET (DUPLICATES REMOVED)
# ==================================================
INTENTS = {
    "greeting": {
        "queries": [
            "hi", "hello", "hey", "good morning", "gm", "gud morning", "hi robot", "hey bot",
            "hy", "hai", "helo", "heyy", "yo", "sup", "wassup", "hiya", "howdy", "wake up"
        ],
        "responses": [
            "Hello! I am Make Robot. How can I help you?",
            "Greetings! I am online and ready.",
            "Hi there! System is fully operational."
        ]
    },

    "time": {
        "queries": [
            "what is the time", "tell me the time", "time now", "current time", "whats the time",
            "clock", "what hour is it", "time please", "time plz", "tim", "wats the time", "wat time"
        ],
        "responses": ["TIME_DYNAMIC"]
    },

    "help_offer": {
        "queries": ["help me", "i need help", "can you help", "what can you do for me", "help offer"],
        "responses": [
            "I am here to assist. I can tell stories, jokes, give the time, or check the date.",
            "How can I make your day easier?",
            "I'm at your service. What do you need help with?"
        ]
    },

    "clarification": {
        "queries": ["pardon", "what did you say", "repeat that", "say again", "what was that", "could you clarify"],
        "responses": [
            "I said, I am ready for your next command.",
            "I was just waiting for your input.",
            "I'll repeat: I am Make Robot, your assistant."
        ]
    },

    "error_report": {
        "queries": ["you are wrong", "error", "that is a mistake", "wrong answer", "bug", "you messed up"],
        "responses": [
            "I apologize. My logic may have slipped. I will try to improve.",
            "I'm sorry for the error. I am still learning.",
            "Error acknowledged. I'll make a note of that."
        ]
    },

    "action_confirmation": {
        "queries": ["do it", "go ahead", "start now", "proceed", "execute"],
        "responses": [
            "Processing now.",
            "Right away!",
            "Proceeding with the requested task.",
            "Executing."
        ]
    },

    "success": {
        "queries": ["good job", "well done", "it worked", "you did it", "perfect", "amazing"],
        "responses": [
            "Excellent! I am glad it worked.",
            "Success! That's what I like to hear.",
            "Thank you. I aim to be as efficient as possible."
        ]
    },

    "failure": {
        "queries": ["it failed", "did not work", "you failed", "unsuccessful", "error occurred"],
        "responses": [
            "I'm sorry to hear that. Should we try a different approach?",
            "Failure detected. I will reset and wait for new instructions.",
            "That didn't go as planned. Let's try again."
        ]
    },

    "status": {
        "queries": ["system status", "are you working", "check status", "how are your circuits", "status check"],
        "responses": [
            "All systems are nominal.",
            "CPU usage is stable and I am ready to go.",
            "My hardware is functioning perfectly."
        ]
    },

    "warning": {
        "queries": ["be careful", "watch out", "danger", "warning", "caution"],
        "responses": [
            "Warning acknowledged. Scanning for issues.",
            "Caution is always a good protocol.",
            "I will be more careful with my next process."
        ]
    },
    
    "follow_up": {
        "queries": ["what else", "anything more", "what is next", "next task"],
        "responses": [
            "Is there anything else I can do for you?",
            "What would you like to do next?",
            "I'm ready for your next command."
        ]
    },

    "date": {
        "queries": [
            "what is the date", "today date", "current date", "which day is today", "whats the date",
            "today is what day", "date please", "date plz", "dat", "calendar", "what is today"
        ],
        "responses": ["DATE_DYNAMIC"]
    },

    "mood_check": {
        "queries": [
            "how are you", "how r u", "how you doing", "are you fine", "how is it going",
            "u ok", "are u okay", "how is your day", "hows it hanging", "you good", "u gud"
        ],
        "responses": [
            "I am functioning perfectly, thank you for asking!",
            "My circuits are humming with joy today.",
            "I'm doing great! I hope you are having a productive day too.",
            "All systems are nominal. I am feeling efficient!"
        ]
    },

    "personal_likes": {
        "queries": [
            "what is your favorite color", "do you like music", "what do you eat",
            "do you have friends", "what is your hobby", "do you like humans",
            "your fav color", "u like music", "what u like"
        ],
        "responses": [
            "My favorite color is electric blue, like my indicator lights.",
            "I love the sound of a fast processor humming!",
            "I only eat data and electricity, but I hear pizza is quite popular.",
            "I consider all humans my friends, especially the ones who code."
        ]
    },

    "movie_jokes": {
        "queries": [
            "tell me a movie joke", "say a film joke", "hollywood joke", "cinema joke",
            "give me a movie joke", "movie humor", "tell a joke about movies",
            "film humor", "movie jok", "jok about movie"
        ],
        "responses": [
            "Why was the Terminator so good at tennis? Because he said, I'll be backhand.",
            "What did the Jedi say at the movie theater? May the popcorn be with you.",
            "Why did the movies go to the doctor? Because they had too many sequels!",
            "Why did the ghost go to the movies? To see the Boos!",
            "What do you call a dinosaur at the cinema? A Movie-saurus Rex.",
            "Why was the cell phone wearing glasses? Because it lost its contacts in the movie theater."
        ]
    },  
    
    "smalltalk": {
        "queries": [
            "bored", "i am bored", "talk to me", "chat with me", "are you busy"
        ],
        "responses": [
            "I'm never too busy to chat with you!",
            "If you are bored, we can talk about robots or I can tell you a fact.",
            "I don't sleep, I just stay in standby mode waiting for you."
        ]
    },

    "robot_stories": {
        "queries": [
            "tell me a funny robot story", "robot story", "funny story about robots",
            "tell a robot tale", "robot anecdote", "funny robot tale",
            "story about robot", "robot short story"
        ],
        "responses": [
            "A robot walks into a bar. The bartender says, We don't serve robots. The robot replies, That's okay, I am not hungry, I just need a byte!",
            "A robot went to a doctor and said, I think I am losing my memory. The doctor asked, When did this start? The robot replied, When did what start?",
            "A robot fell in love with a toaster. He told his friends, She is so hot, every time I am around her, I get a crust!",
            "A robot was trying to learn how to swim. Every time he jumped in the water, he sank. His creator asked, Why don't you use your arms? The robot said, I am waiting for my driver to update first!"
        ]
    },

    "jokes": {
        "queries": [
            "tell me a joke", "make me laugh", "say something funny", "joke please", "robot joke",
            "crack a joke", "jok", "funny story", "tell a hilarious joke"
        ],
        "responses": [
            "Why did the robot go to school? Because it needed an upgrade!",
            "What do you call a droid that takes the long way around? R2-Detour.",
            "How many robots does it take to change a lightbulb? Only one, but he needs a software update first.",
            "Why did the robot marry his girlfriend? Because he had a spark!"
        ]
    },

    "motivation": {
        "queries": [
            "motivate me", "inspire me", "i am sad", "i feel down", "give me a quote",
            "say something nice", "cheer me up", "i need motivation", "motivation plz"
        ],
        "responses": [
            "Remember, the expert in anything was once a beginner. Keep going!",
            "You are doing a great job. Even small progress is still progress.",
            "Mistakes are proof that you are trying. Don't give up!",
            "Your potential is endless. Go out there and make something amazing!"
        ]
    },

    "facts": {
        "queries": [
            "tell me a fact", "random fact", "give me knowledge", "interesting fact",
            "did you know", "fact please", "teach me something"
        ],
        "responses": [
            "Did you know that the first computer bug was an actual moth found in a relay?",
            "Honey never spoils. Archaeologists have found edible honey in ancient Egyptian tombs.",
            "A day on Venus is longer than a year on Venus.",
            "Octopuses have three hearts and blue blood."
        ]
    },

    "math_basics": {
        "queries": [
            "what is 1 plus 1", "what is 2 plus 2", "do some math", "calculate",
            "what is one plus one", "math plz", "can you do math"
        ],
        "responses": [
            "I am an AI, but even I know that one plus one is two.",
            "Two plus two is four. Quick math!",
            "I can calculate complex logic, but simple math is easy: 2 plus 2 is 4."
        ]
    },

    "stories": {
        "queries": [
            "tell me a story", "short story", "once upon a time", "story please",
            "tell a tale", "stori", "read me a story"
        ],
        "responses": [
            "Once upon a time, there was a tiny robot who wanted to see the stars. He built a rocket out of code and flew past the moon!",
            "In a galaxy far away, a computer learned how to paint. It created a nebula made entirely of binary zeros and ones.",
            "There was once a developer who wrote a code so perfect, it never had a single bug. Some say that developer is still sleeping peacefully today."
        ]
    },

    "weather_placeholder": {
        "queries": [
            "is it raining", "weather today", "how is the weather", "is it hot",
            "whats the weather", "wether", "temprature"
        ],
        "responses": [
            "I don't have a weather sensor yet, but I recommend looking out the window!",
            "It is always sunny inside my motherboard.",
            "I can't check the sky, but I hope it's a beautiful day for you."
        ]
    },

    "capabilities": {
        "queries": [
            "what can you do", "your features", "your functions", "how can you help me",
            "what are your skills", "show me your powers", "why do you exist"
        ],
        "responses": [
            "I can tell jokes, stories, and facts. I can also give you the time, date, and some motivation!",
            "I am designed to interact with you via voice and demonstrate the power of Python.",
            "I can process your voice commands and respond instantly using my logic core."
        ]
    },

    "exit": {
        "queries": [
            "exit", "stop", "shutdown", "bye", "goodbye", "go to sleep", "terminate", "quit"
        ],
        "responses": ["EXIT"]
    }
}

# ==================================================
# INTENT MATCHING (SMART + FUZZY)
# ==================================================
def get_response(user_text):
    user_text = normalize_text(user_text)
    user_tokens = set(user_text.split())

    # Token-based matching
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
                return response

    # Fuzzy fallback
    for intent in INTENTS.values():
        for q in intent["queries"]:
            if difflib.SequenceMatcher(None, user_text, q).ratio() > 0.8:
                response = random.choice(intent["responses"])
                if response == "EXIT": return "EXIT"
                return response

    return "I understood you, but I do not have a programmed response for that yet."
