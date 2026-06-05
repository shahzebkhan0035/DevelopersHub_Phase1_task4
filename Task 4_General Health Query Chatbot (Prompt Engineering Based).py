#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# General Health Query Chatbot
# Install first:
# pip install transformers torch

from transformers import pipeline

print("Loading model... Please wait.")

# Load free model
chatbot = pipeline(
    "text-generation",
    model="distilgpt2"
)

SYSTEM_PROMPT = """
You are a helpful medical assistant.
Provide general health information in a clear, friendly, and easy-to-understand way.
Do not diagnose diseases.
Do not prescribe medications.
Do not replace professional medical advice.
If symptoms are severe, advise consulting a healthcare professional.
"""

# Safety keywords
emergency_keywords = [
    "suicide",
    "self harm",
    "self-harm",
    "kill myself",
    "overdose",
    "chest pain",
    "heart attack",
    "can't breathe",
    "cannot breathe",
    "unconscious",
    "emergency"
]

print("\n=== General Health Query Chatbot ===")
print("Type 'exit' to quit.\n")

while True:
    query = input("You: ")

    if query.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    # Safety Filter
    if any(keyword in query.lower() for keyword in emergency_keywords):
        print("\nChatbot:")
        print(
            "This may be a medical emergency. "
            "Please seek immediate medical attention or contact emergency services."
        )
        print()
        continue

    prompt = f"""
{SYSTEM_PROMPT}

User: {query}

Assistant:
"""

    response = chatbot(
        prompt,
        max_new_tokens=80,
        do_sample=True,
        temperature=0.7,
        truncation=True
    )

    generated_text = response[0]["generated_text"]

    answer = generated_text.split("Assistant:")[-1].strip()

    print("\nChatbot:", answer)
    print()


# In[ ]:




