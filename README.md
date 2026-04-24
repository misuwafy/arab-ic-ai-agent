# 🤖 Arabic AI Agent

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.38+-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io)
[![OpenAI](https://img.shields.io/badge/OpenAI-Function_Calling-412991?logo=openai&logoColor=white)](https://platform.openai.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A bilingual (Arabic/English) AI chatbot powered by **OpenAI Function Calling**. The agent autonomously decides when to use tools like web search, translation, summarization, and weather lookup — then synthesizes results into natural responses.

![Arabic AI Agent Demo](screenshots/demo.png)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🗣️ **Bilingual Chat** | Responds in Arabic or English based on user input |
| 🧠 **Function Calling** | LLM autonomously selects and invokes tools |
| 🔍 **Web Search** | Real-time search via DuckDuckGo (no API key) |
| 🌐 **Translation** | Arabic ↔ English translation |
| 📝 **Summarization** | Condense long text into key points |
| 🌤️ **Weather** | Live weather via Open-Meteo (no API key) |
| 🔧 **Tool Transparency** | UI shows full tool call traces |
| 📱 **RTL Support** | Proper right-to-left rendering for Arabic |

---

## 🏗️ Architecture

```
User → Streamlit UI → ArabicAgent → OpenAI API (GPT-4o-mini)
                                         ↓
                                   Tool Decision
                                    ↙  ↓  ↘  ↘
                              Search Translate Summarize Weather
                                    ↘  ↓  ↙  ↙
                               Synthesize Response → User
```

---

## 🚀 Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/arabic-ai-agent.git
cd arabic-ai-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API key

```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 4. Run the app

```bash
# Streamlit UI (recommended)
streamlit run ui/streamlit_app.py

# Or FastAPI backend only
uvicorn app.main:app --reload
```

Open http://localhost:8501 and start chatting!

---

## 💬 Example Conversations

| User Message | Agent Action | Response Language |
|-------------|-------------|-------------------|
| ما هو الطقس في الرياض؟ | `get_weather("الرياض")` | Arabic 🇸🇦 |
| Translate "مرحبا بالعالم" to English | `translate_text(...)` | English 🇬🇧 |
| Search for latest Python news | `web_search(...)` | English 🇬🇧 |
| لخص هذا النص: ... | `summarize_text(...)` | Arabic 🇸🇦 |

---

## 📁 Project Structure

```
arabic-ai-agent/
├── app/
│   ├── main.py              # FastAPI REST backend
│   ├── agent.py             # LLM agent with function calling
│   └── tools/
│       ├── search.py        # DuckDuckGo web search
│       ├── translate.py     # Arabic↔English translation
│       ├── summarize.py     # Text summarization
│       └── weather.py       # Open-Meteo weather
├── ui/
│   └── streamlit_app.py     # Streamlit chat interface
├── .env.example
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

- **[OpenAI API](https://platform.openai.com)** — GPT-4o-mini with function calling
- **[FastAPI](https://fastapi.tiangolo.com)** — High-performance REST backend
- **[Streamlit](https://streamlit.io)** — Interactive chat UI
- **[DuckDuckGo API](https://duckduckgo.com)** — Free web search (no key required)
- **[Open-Meteo API](https://open-meteo.com)** — Free weather data (no key required)

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

---

⭐ **If you found this useful, give it a star!**
