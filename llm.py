from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace

from langchain_openai import ChatOpenAI

def load_llm():
    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7
    )
