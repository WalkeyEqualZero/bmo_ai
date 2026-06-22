import ollama
import json

tools = [
    {
        'type': 'function',
        'function': {
            'name': 'search_duckduckgo',
            'description': 'Поиск информации в интернете через DuckDuckGo',
            'parameters': {
                'type': 'object',
                'properties': {
                    'query': {'type': 'string', 'description': 'Поисковый запрос'}
                },
                'required': ['query']
            }
        }
    },
    {
        'type': 'function',
        'function': {
            'name': 'get_weather',
            'description': 'Узнать текущую погоду или прогноз',
            'parameters': {
                'type': 'object',
                'properties': {
                    'city': {'type': 'string', 'description': 'Название города'},
                    'days': {'type': 'integer', 'description': 'Количество дней прогноза (по умолчанию 1)'}
                },
                'required': ['city']
            }
        }
    },
    {
        'type': 'function',
        'function': {
            'name': 'play_music',
            'description': 'Включить музыку или плейлист',
            'parameters': {
                'type': 'object',
                'properties': {
                    'track_or_artist': {'type': 'string', 'description': 'Название трека, артист или жанр'}
                },
                'required': ['track_or_artist']
            }
        }
    },
    {
        'type': 'function',
        'function': {
            'name': 'set_timer',
            'description': 'Установить таймер или будильник',
            'parameters': {
                'type': 'object',
                'properties': {
                    'minutes': {'type': 'integer', 'description': 'Через сколько минут сработает таймер'},
                    'label': {'type': 'string', 'description': 'Напоминание/подпись к таймеру'}
                },
                'required': ['minutes']
            }
        }
    }
]


def router_llm(user_prompt: str):
    response = ollama.chat(
        model='qwen2.5:3b',
        messages=[
            {'role': 'system', 'content': 'Ты полезный ассистент. Используй инструменты когда нужно.'},
            {'role': 'user', 'content': user_prompt}
        ],
        tools=tools,
        options={
            'num_ctx': 2048,
            'temperature': 0.3
        }
    )

    message = response['message']

    if message.tool_calls:
        for tool_call in message.tool_calls:
            tool_name = tool_call.function.name
            tool_args = tool_call.function.arguments

            print(f"роутер выбрал: {tool_name}")
            print(f"аргументы: {json.dumps(tool_args, ensure_ascii=False)}")

            return tool_name, tool_args
    else:
        print("инструменты не нужны. Обычный ответ:")
        print(message.content)
        return None, message.content



router_llm("Какая погода в Мурманске после завтра?")
router_llm("Эй включи что нибудь из альбома in rainbows radiohead")
router_llm("что ты умеешь делать и чем пользоваться?")