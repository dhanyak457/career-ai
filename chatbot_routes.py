from flask import Blueprint, request, jsonify
import os
import random

chatbot_bp = Blueprint("chatbot", __name__)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_KEY")
try:
    import openai
    if OPENAI_API_KEY:
        openai.api_key = OPENAI_API_KEY
except ImportError:
    openai = None

DEFAULT_RESPONSES = [
    "I can help you explore careers, skills, mentors, and personality insights. What would you like to know?",
    "Try asking about your ideal career path, the skills you need, or how to use the personality test.",
    "CareerAI suggests thinking about your strengths first, then matching your strengths with roles that suit your style.",
]

SYSTEM_PROMPT = (
    "You are CareerAI, a friendly career guidance assistant. "
    "Give concise, helpful answers about career paths, skills, mentorship, personality tests, and professional development. "
    "Do not claim to see user data beyond the conversation. "
    "If you are unsure, provide a general career-planning recommendation."
)


def ask_ai(message):
    if not openai or not OPENAI_API_KEY:
        return None
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message},
            ],
            max_tokens=250,
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()
    except Exception:
        return None


@chatbot_bp.route("/message", methods=["POST"])
def chatbot_message():
    data = request.get_json() or {}
    message = (data.get("message", "") or "").strip()
    if not message:
        return jsonify({"reply": "Please type a question for the career assistant."}), 400

    ai_reply = ask_ai(message)
    if ai_reply:
        return jsonify({"reply": ai_reply})

    text = message.lower()
    if any(term in text for term in ["hello", "hi", "hey"]):
        reply = "Hello! I'm your CareerAI assistant. Ask me about career matching, skill gaps, mentors, or the personality test."
    elif any(term in text for term in ["personality", "personality test", "profile", "type"]):
        reply = "The Personality Test page can help you discover your natural work style. Answer the five quick questions there to get a recommended profile."
    elif any(term in text for term in ["career", "job", "role", "industry"]):
        reply = "Share your interests, strengths, and goals, and I can help point you toward the best career types in this app. Use the quiz and personality test for personalized matching."
    elif any(term in text for term in ["skills", "skill", "learn", "training"]):
        reply = "You can check the Skill Tracker and career details for recommended skills. Focus on the skills you enjoy and the ones that are missing for your chosen career."
    elif any(term in text for term in ["mentor", "mentors", "coaching"]):
        reply = "Our mentor section helps you connect with industry professionals. Use it to find guidance and real-world career advice."
    else:
        reply = random.choice(DEFAULT_RESPONSES)

    return jsonify({"reply": reply})
