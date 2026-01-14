from transformers import pipeline

llm = pipeline("text-generation", model="gpt2")   # free model

prompt = "What is capital of russia."

output = llm(prompt, max_new_tokens=60, do_sample=True, temperature=0.7)

print(output[0]["generated_text"])
