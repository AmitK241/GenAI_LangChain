from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from dotenv import load_dotenv

load_dotenv()

# ---------------- MODEL ---------------- #

model = ChatGroq(
    model="llama-3.3-70b-versatile"
)

parser = StrOutputParser()

# ---------------- PROMPT ---------------- #

prompt = PromptTemplate(
    template="Write a joke about {topic}",
    input_variables=["topic"]
)

# ---------------- CUSTOM FUNCTION ---------------- #

def clean_text(text):
    return text.strip().upper()

cleaner = RunnableLambda(clean_text)

# ---------------- CHAIN ---------------- #

chain = prompt | model | parser | cleaner

# ---------------- RUN ---------------- #

result = chain.invoke({
    "topic": "AI"
})

print(result)