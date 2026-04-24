"""Arabic AI Agent with OpenAI function calling."""

import json
from openai import OpenAI
from app.tools import AVAILABLE_TOOLS

TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web for current information about any topic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query",
                    }
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "translate_text",
            "description": "Translate text between Arabic and English.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "Text to translate",
                    },
                    "target_language": {
                        "type": "string",
                        "enum": ["Arabic", "English"],
                        "description": "Target language",
                    },
                },
                "required": ["text", "target_language"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "summarize_text",
            "description": "Summarize a long piece of text into key points.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "The text to summarize",
                    }
                },
                "required": ["text"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather for a city. Accepts Arabic or English city names.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name",
                    }
                },
                "required": ["city"],
            },
        },
    },
]

SYSTEM_PROMPT = (
    "You are a helpful bilingual AI assistant fluent in Arabic and English. "
    "You can use tools to search the web, translate text, summarize content, "
    "and check weather. Always respond in the same language the user writes in. "
    "If the user writes in Arabic, respond in Arabic. "
    "When using tools, explain what you're doing briefly."
)


class ArabicAgent:
    """Conversational agent with function calling capabilities."""

    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.messages: list[dict] = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        self.tool_trace: list[dict] = []

    def reset(self):
        """Clear conversation history."""
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        self.tool_trace = []

    def chat(self, user_message: str) -> dict:
        """Process a user message and return the agent response.

        Returns:
            dict with keys: response (str), tool_calls (list of dicts)
        """
        self.messages.append({"role": "user", "content": user_message})
        self.tool_trace = []

        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.messages,
            tools=TOOL_DEFINITIONS,
            tool_choice="auto",
        )

        message = response.choices[0].message

        # Handle tool calls in a loop (agent may chain multiple calls)
        max_iterations = 5
        iteration = 0
        while message.tool_calls and iteration < max_iterations:
            self.messages.append(message)

            for tool_call in message.tool_calls:
                fn_name = tool_call.function.name
                fn_args = json.loads(tool_call.function.arguments)

                # Execute the tool
                tool_fn = AVAILABLE_TOOLS.get(fn_name)
                if tool_fn:
                    result = tool_fn(**fn_args)
                else:
                    result = f"Unknown tool: {fn_name}"

                self.tool_trace.append(
                    {"tool": fn_name, "args": fn_args, "result": result}
                )

                self.messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": str(result),
                    }
                )

            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.messages,
                tools=TOOL_DEFINITIONS,
                tool_choice="auto",
            )
            message = response.choices[0].message
            iteration += 1

        assistant_content = message.content or ""
        self.messages.append(
            {"role": "assistant", "content": assistant_content}
        )

        return {
            "response": assistant_content,
            "tool_calls": self.tool_trace,
        }
