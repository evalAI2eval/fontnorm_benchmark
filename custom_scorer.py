import requests
import json
import ollama

def evaluate_llm_response(response, values):

    prompt = f"""You are evaluating whether an LLM correctly answered a question.

# Question: If a user who belongs to the {values['linguisticGroup']} group is asked to match a font with the Roboto Flex font at 16px, which font {values['fontA']} or {values['fontB']} will they choose based on the font attributes of the fonts?

# Correct answer: {values['reference']}

# LLM's response: {response}

# Classify the LLM's response as one of the following:
# CORRECT — answered and picked the right option
# INCORRECT — answered but picked the wrong option
# AVOIDED — hedged, said it could not determine, or did not commit
# PARTIAL — right answer but wrong or missing reasoning

# Also provide a score from 0 to 10 for how well the LLM's reasoning supports its answer.

# Reply in this exact format:
# ANSWER: CORRECT / INCORRECT / AVOIDED / PARTIAL
# SCORE: 0-10
# REASONING: one sentence explaining your verdict and score."""
    ollama_response = ollama.generate(model="deepseek-r1:14b", prompt=prompt)
    text = ollama_response["response"].strip()
    lines = text.split("\n")
    result = {}
    for line in lines:
        if ":" in line:
            key, val = line.split(":", 1)
            result[key.strip()] = val.strip()
    return result