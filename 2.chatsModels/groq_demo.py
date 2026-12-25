from langchain_groq import ChatGroq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq model
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# Invoke the model
result = model.invoke("What is the capital of Nepal?")

# Print response
print(result.content)
