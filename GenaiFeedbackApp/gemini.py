import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# Set your API key
GOOGLE_API_KEY = "AIzaSyD9fhp3EJ7f6KqlFEdrkghUuw3mNOjhwZw"
os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

# Initialize Gemini model
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.1)

# Define prompt template
prompt = ChatPromptTemplate.from_template(
    "Analyze the following customer feedback:\n{feedback}\n\n"
    "Classify the statement as negative, positive, or neutral feedback. Only give the answer."
)

# Build chain (prompt → model)
chain = prompt | llm


def sentiment(sentence: str) -> str:
    """Analyze sentiment of a given feedback sentence."""
    response = chain.invoke({"feedback": sentence})
    return response.content
