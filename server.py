from flask import Flask, request, jsonify
from flask_cors import CORS
from core import ChatBrain # Imports changed to reference the new 'core.py' module

# --- Flask App and ChatBrain Initialization ---

app = Flask(__name__)
CORS(app)  
chat_brain = ChatBrain() 

# --- Flask Routes ---

@app.route("/chat", methods=["POST"])
def chat():
    """Handles conversational and Q&A requests."""
    try:
        user_msg = request.json.get("message", "")
        if not user_msg:
            return jsonify({"error": "Missing 'message' in request."}), 400
            
        bot_reply = chat_brain.get_response(user_msg)
        
        return jsonify({"response": bot_reply})
        
    except Exception as e:
        print(f"An error occurred in /chat: {e}")
        return jsonify({"error": "An internal server error occurred."}), 500


@app.route("/learn", methods=["POST"])
def learn_new():
    """Endpoint to teach the bot a new Q/A pair."""
    try:
        data = request.json
        question = data.get("question")
        answer = data.get("answer")
        
        if question and answer:
            chat_brain.learn_new(question, answer)
            return jsonify({"message": "Successfully learned new Q/A pair."}), 200
        else:
            return jsonify({"error": "Missing 'question' or 'answer' in request."}), 400

    except Exception as e:
        print(f"An error occurred in /learn: {e}")
        return jsonify({"error": "An internal server error occurred."}), 500

# --- Main Execution ---

if __name__ == "__main__":
    print("\n--- Starting ChatBotService Flask Server ---")
    app.run(debug=True, host='127.0.0.1', port=5000)