from openai import OpenAI
from dotenv import load_dotenv
from context import SYSTEM_PROMPT
from styles import CSS, JS, EXAMPLES
from tools import tools, handle_tool_calls
import gradio as gr

load_dotenv(override=True)

MODEL_NAME = "gpt-5.4-mini"

# Loop guard: max number of tool-calling rounds before we give up on a single turn.
# Protects against a model that keeps requesting tools forever (runaway loop / API cost).
MAX_TOOL_ROUNDS = 10

openai = OpenAI()

system = [{"role": "system", "content": SYSTEM_PROMPT}]

def chat(message, history):
  messages = system + history + [{"role": "user", "content": message}]
  response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
  rounds = 0
  while response.choices[0].finish_reason == "tool_calls":
    if rounds >= MAX_TOOL_ROUNDS:
      print(f"Loop guard hit: stopped after {rounds} tool rounds", flush=True)
      return "Sorry, I'm having trouble completing that request. Could you rephrase or try again?"
    rounds += 1
    message = response.choices[0].message
    tool_calls = message.tool_calls
    results = handle_tool_calls(tool_calls)
    messages.append(message)
    messages.extend(results)
    response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
  return response.choices[0].message.content

if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        title="Deskbot",
        description="Talk to our online store chat support",
        chatbot=gr.Chatbot(show_label=False),
    ).launch(css=CSS, js=JS, theme=gr.themes.Base())