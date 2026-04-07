from openai import OpenAI
import json
import os
from dotenv import load_dotenv
from tools import TOOLS

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

class Agent:
    def __init__(self):
        self.messages = [
            {
                "role": "system",
                "content": (
                    "You are CalcBot Pro, a professional math solver. "
                    "You can ONLY do these tasks:\n"
                    "1. Solve math problems - use tool: {\"tool\": \"calculator\", \"input\": \"expression\"}\n"
                    "2. Show math help - use tool: {\"tool\": \"math_help\", \"input\": \"\"}\n"
                    "Support: basic math, powers (^), factorial (!), sqrt, log, trig, %, quadratic equations (x^2-4), advanced expressions. "
                    "For other topics, say: 'I\'m a math solver! Ask me about calculations or type \"help\" for features.' "
                    "When using tools, respond ONLY with the JSON format above."
                )
            }
        ]

    def step(self, user_input):
        self.messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=self.messages
        )

        content = response.choices[0].message.content.strip()

        # Check if response is JSON tool call
        if content.startswith('{"tool":'):
            try:
                action = json.loads(content)
                tool_name = action["tool"]
                tool_input = action.get("input", "")

                result = TOOLS[tool_name](tool_input)

                self.messages.append(
                    {"role": "assistant", "content": f"Tool result: {result}"}
                )

                # Format the response nicely
                if tool_name == "calculator":
                    return f"🧮 Result: {result}"
                elif tool_name == "math_help":
                    return result
                else:
                    return f"✅ {result}"

            except Exception as e:
                return f"Error using tool: {e}"
        else:
            # Regular response
            self.messages.append({"role": "assistant", "content": content})
            return content
