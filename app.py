from flask import Flask, request, jsonify
from flask_cors import CORS
import openai
import time
import re

# === OpenAI Configuration ===
openai.REDACTED_SECRET_ASSIGNMENT =REDACTED_SECRET
assistant_id = "asst_kQyoA1qd3Dp53Fh1vlkIWBcQ"

# === Flask App Setup ===
app = Flask(__name__)
CORS(app)

# === Create Thread Once ===
thread = openai.beta.threads.create()
thread_id = thread.id

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        question = data.get("question", "").strip()

        if not question:
            return jsonify({"error": "No question provided"}), 400

        # Step 1: Send message
        openai.beta.threads.messages.create(
            thread_id=thread_id,
            role="user",
            content=question
        )

        # Step 2: Start assistant run
        run = openai.beta.threads.runs.create(
            thread_id=thread_id,
            assistant_id=assistant_id
        )

        # Step 3: Wait until the run completes
        while True:
            run_status = openai.beta.threads.runs.retrieve(
                thread_id=thread_id,
                run_id=run.id
            )
            if run_status.status in ["completed", "failed", "cancelled"]:
                break
            time.sleep(1)

        # Step 4: Get last assistant reply
        messages = openai.beta.threads.messages.list(thread_id=thread_id)
        assistant_reply = next(
            (m for m in sorted(messages.data, key=lambda x: x.created_at, reverse=True)
             if m.role == "assistant"),
            None
        )

        answer = assistant_reply.content[0].text.value if assistant_reply else "⚠️ No reply from assistant."

        # ✅ Remove any file references like  
        cleaned_answer = re.sub(r'【.*?\.pdf】', '', answer).strip()

        return jsonify({"response": cleaned_answer})

    except Exception as e:
        print("❌ Error:", e)
        return jsonify({"error": str(e)}), 500

# === Run Flask Server ===
if __name__ == "__main__":
    app.run(debug=True, port=5000)
