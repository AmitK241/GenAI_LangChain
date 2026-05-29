from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableLambda
from dotenv import load_dotenv

load_dotenv()

# ---------------- MODELS ---------------- #

model = ChatGroq(
    model="llama-3.3-70b-versatile"
)

parser = StrOutputParser()

# ---------------- PROMPTS ---------------- #

joke_prompt = PromptTemplate(
    template="""
    Write a funny joke about {topic}.
    Make it creative and short.
    """,
    input_variables=["topic"]
)

explain_prompt = PromptTemplate(
    template="""
    Explain why this joke is funny:

    {joke}
    """,
    input_variables=["joke"]
)

summary_prompt = PromptTemplate(
    template="""
    Summarize this explanation in one line:

    {explanation}
    """,
    input_variables=["explanation"]
)

# ---------------- CUSTOM FUNCTIONS ---------------- #

def clean_text(text):
    return text.strip()

cleaner = RunnableLambda(clean_text)

# ---------------- CHAINS ---------------- #

# Step 1 → Generate Joke
joke_chain = joke_prompt | model | parser | cleaner

# Step 2 → Explain Joke
explanation_chain = (
    explain_prompt
    | model
    | parser
    | cleaner
)

# Step 3 → Summarize Explanation
summary_chain = (
    summary_prompt
    | model
    | parser
    | cleaner
)

# ---------------- MAIN SEQUENCE ---------------- #

full_chain = RunnableSequence(
    joke_chain,
    RunnableLambda(lambda joke: {"joke": joke}),
    explanation_chain,
    RunnableLambda(lambda explanation: {"explanation": explanation}),
    summary_chain
)

# ---------------- RUN ---------------- #

result = full_chain.invoke({
    "topic": "Artificial Intelligence"
})

print(result)