# General Health Query Chatbot

## Task Objective

The objective of this project is to build a chatbot that can answer general health-related questions using a Large Language Model (LLM). The chatbot is designed to provide clear, friendly, and informative responses while avoiding harmful medical advice.

## Dataset Used

No dataset was required for this project. The chatbot generates responses using a pre-trained Large Language Model through an API.

## Model Applied

### Large Language Model (LLM)

The chatbot uses an LLM such as:

* OpenAI GPT-3.5 Turbo (via API)
* Mistral-7B-Instruct (via Hugging Face)

### Prompt Engineering

A system prompt is used to guide the model's behavior:

"Act like a helpful medical assistant. Provide clear, friendly, and easy-to-understand health information. Do not diagnose diseases, prescribe medications, or replace professional medical advice. Encourage users to consult healthcare professionals for serious concerns."

## Safety Features

* Avoids providing medical diagnoses.
* Avoids prescribing treatments or medications.
* Encourages consultation with healthcare professionals.
* Detects emergency-related keywords and advises immediate medical attention.
* Provides educational information only.

## Libraries Used

* Python
* OpenAI API or Hugging Face Transformers
* Requests (optional)

## Example Queries

### Query 1

What causes a sore throat?

### Response

A sore throat can be caused by viral infections, bacterial infections, allergies, dry air, or irritation from smoke and pollution. If symptoms are severe or persistent, consult a healthcare professional.

### Query 2

Is paracetamol safe for children?

### Response

Paracetamol is commonly used for children when given in the correct dosage based on age and weight. Always follow the instructions on the medication label or consult a healthcare professional before giving medication to a child.

## Key Results and Findings

* The chatbot successfully answered general health-related questions.
* Prompt engineering improved response clarity and friendliness.
* Safety filters helped prevent potentially harmful medical advice.
* The chatbot provided educational information while encouraging professional medical consultation when appropriate.

## Conclusion

This project demonstrates how Large Language Models can be used to create helpful health information chatbots. By combining prompt engineering and safety measures, the chatbot can provide useful general health guidance while maintaining responsible AI practices.
