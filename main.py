import ollama
import pandas as pd

# Models
model='llama3.1'

# Initialize the Ollama client
client = ollama.Client()


response = client.generate(model=model, prompt=prompt)