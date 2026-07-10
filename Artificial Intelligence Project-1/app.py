from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    raw_input = data.get('message', '')
    clean_input = raw_input.lower().strip().replace("?", "").replace("!", "")

    response = ""

    # Exit Strategy
    if clean_input in ["quit", "exit", "bye"]:
        response = "Goodbye! Shutting down..."
    # Pattern Matching
    elif clean_input in ["hello", "hi", "hey"]:
        response = "Hello there! Welcome to DecodeLabs. How can I assist you today?"
    elif clean_input == "what is your name":
        response = "I am an Industrial Training Kit Chatbot powered by DecodeLabs."
    elif clean_input == "what can you do":
        response = "I can answer basic greetings and FAQs based on my deterministic logic engine."
    elif clean_input == "how do you work":
        response = "I use deterministic if-else logic to process your text. I have zero hallucination risk."
    elif clean_input == "who created you":
        response = "I was built as part of the DecodeLabs Industrial Training Kit. Developed By Mudasir Yaseen (Intern at DecodeLabs)"
    elif clean_input == "are you sentient":
        response = "No, I am a rule-based AI. My responses are 100% hard-coded for maximum safety."
    else:
        # Fallback Branch
        response = "I'm not sure I understand that. Could you try rephrasing?"

    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(port=5001, debug=True)
