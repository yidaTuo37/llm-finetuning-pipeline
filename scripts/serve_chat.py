import sys
import gradio as gr
from openai import OpenAI

url, model, port = sys.argv[1:]
client = OpenAI(base_url=url+"/v1", api_key="local")
def reply(message, history):
    messages = [{"role": item["role"], "content": item["content"]} for item in history]
    messages.append({"role":"user","content":message})
    result = client.chat.completions.create(model=model, messages=messages, max_tokens=256)
    return result.choices[0].message.content

import inspect
options = {"type":"messages"} if "type" in inspect.signature(gr.ChatInterface).parameters else {}
gr.ChatInterface(reply, title=model, **options).launch(server_name="127.0.0.1", server_port=int(port), share=False)
