from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

# Load API key
load_dotenv()

# Initialize Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# Ask a question
result = model.invoke("What is the capital of Nepal?")

# Print response
print(result.content)
