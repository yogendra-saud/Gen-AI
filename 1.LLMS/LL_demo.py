from langchain_groq import ChatGroq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# Invoke the model
result = llm.invoke("What is the capital of India?")

# Print the response
print(result.content)
