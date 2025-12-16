from config import get_deepseek_client

DEFAULT_PROMPT_BODY = """- 👤 Основные данные
- 💼 Профессиональный профиль
- 🌍 География и путешествия
- 🎨 Интересы
- 💡 Ценности
- 🔑 Итоговый образ
- ✍ Нарративный портрет"""

SYSTEM_INSTRUCTION = "Ты — ассистент, создающий психологический и профессиональный портрет человека."

def analyze_with_llm(combined_input: str) -> str:
    client = get_deepseek_client()
    user_prompt = f"Проанализируй всю доступную информацию:\n\n{combined_input}\n\nСоставь структурированный отчёт:\n{DEFAULT_PROMPT_BODY}"

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": SYSTEM_INSTRUCTION},
            {"role": "user", "content": user_prompt}
        ],
        timeout=60
    )
    return response.choices[0].message.content