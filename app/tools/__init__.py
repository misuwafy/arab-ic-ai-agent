from app.tools.search import web_search
from app.tools.translate import translate_text
from app.tools.summarize import summarize_text
from app.tools.weather import get_weather

AVAILABLE_TOOLS = {
    "web_search": web_search,
    "translate_text": translate_text,
    "summarize_text": summarize_text,
    "get_weather": get_weather,
}
