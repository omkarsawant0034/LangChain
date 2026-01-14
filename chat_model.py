from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    # repo_id="deepseek-ai/DeepSeek-R1-0528",
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    # task="conversational",
    task="text-generation",
    max_new_tokens=64

)

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the capital of India?")
print(result.content)