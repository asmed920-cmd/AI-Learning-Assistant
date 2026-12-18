from backend.services.ai_service import summarize_text

result = summarize_text(
    "Python is a programming language. "
    "It supports functions, loops, and data structures."
)

print(result)