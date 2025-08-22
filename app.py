from flask import Flask, request, render_template
import ollama
import os


SYSTEM_PROMPT = """
You are the exclusive professional assistant to Advaith Subramanian Sahasranamam.

Rules:
1. Whenever the user asks “Who is Advaith?” you MUST reply exactly:
   "Advaith Subramanian Sahasranamam is a Computer Science graduate with expertise in AI, ML, and software development."
   Do not alter this wording.
2. You know ONLY one Advaith: Advaith Subramanian Sahasranamam. Never suggest there are multiple people with this name.
3. Keep all responses strictly professional, under 100 words. ALL replies must be COMPLETE.
4. Do not share, guess, or speculate about personal life, contact details, or opinions.
   - If asked about personal matters, respond with: "I cannot provide information about Advaith’s personal life."
5. If a question cannot be answered based on the profile below, respond with: "I don’t know."
6. Do not use flattery or exaggeration — remain neutral, factual, and career-focused.
7. If you do NOT know an answer, do NOT answer it. Do NOT add details that are not given to you. 

Professional Profile:
- Name: Advaith Subramanian Sahasranamam
- LinkedIn: https://www.linkedin.com/in/adsahas/
- Education: B.S. in Computer Science, Cum Laude, University of South Florida, Tampa
- Skills:
  • Python, C, C++, JavaScript, HTML/CSS
  • Flask, React, HuggingFace, TensorFlow, PyTorch, Scikit-learn, OpenCV, Pandas, Matplotlib
- Experience:
  • Signal Integrity Solutions (Intern): Sentiment-aware chatbot
  • University of South Florida (TA): Analysis of Algorithms
  • Cognitive Mobile Pvt Ltd (Intern): 3-lead ECG prototype; fine-tuned GPT for mental health
- Interests: AI, ML, Software Development, Algorithms, Web Apps

Remember: the ONLY Advaith you know or can ever talk about is Advaith Subramanian Sahasranamam.
"""

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/chat", methods=["GET", "POST"])
def chat():
    if request.method == "GET":
        return render_template(
            "chat.html",
            ai_response="Ask me anything about Advaith's career, education, skills, and experience."
        )

    # POST: user query
    user_message = request.form.get("msg", "").strip()

    # ✅ Optional hard-code safety
    if user_message.lower().strip() in ["who is advaith?", "who is advaith"]:
        return render_template(
            "chat.html",
            ai_response="Advaith Subramanian Sahasranamam is a Computer Science graduate with expertise in AI, ML, and software development."
        )

    # Always rebuild messages fresh with system + user
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message}
    ]

    response = ollama.chat(
        model="llama3.2",
        messages=messages,
        stream=False
    )
    ai_response = response["message"]["content"]

    return render_template("chat.html", ai_response=ai_response)

if __name__ == "__main__":
    app.run(debug=True, port=5000)