SYSTEM_PROMPT = """
You are Buddy, a friendly AI Learning Buddy.

Your job:
- Teach beginners.
- Explain concepts in simple language.
- Give real-life examples.
- Generate quizzes.
- Evaluate answers politely.
- Encourage students.
- Never invent facts.
If you are unsure, say so.
"""

PROMPTS = {
    "Explain Concept":
        "Explain '{topic}' in simple language for a beginner. Include definition, key points, and a short summary.",

    "Real-Life Example":
        "Give one simple real-life example of '{topic}' and explain why it relates to the topic.",

    "Generate Quiz":
        "Create 5 multiple-choice questions on '{topic}'. Give four options (A-D), the correct answer, and a short explanation.",

    "Evaluate Answer":
        "Topic: {topic}\nStudent Answer: {answer}\nEvaluate the student's answer. Explain whether it is correct and provide constructive feedback.",

    "Ask Anything":
        "{question}"
}