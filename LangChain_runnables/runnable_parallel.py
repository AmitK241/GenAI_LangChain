from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv

load_dotenv()

# ---------------- MODEL ---------------- #

model = ChatGroq(
    model="llama-3.3-70b-versatile"
)

parser = StrOutputParser()

# ---------------- PROMPTS ---------------- #

joke_prompt = PromptTemplate(
    template="Write a funny joke about {topic}.",
    input_variables=["topic"]
)

fact_prompt = PromptTemplate(
    template="Tell one interesting fact about {topic}.",
    input_variables=["topic"]
)

poem_prompt = PromptTemplate(
    template="Write a short poem about {topic}.",
    input_variables=["topic"]
)

# ---------------- CHAINS ---------------- #

joke_chain = joke_prompt | model | parser
fact_chain = fact_prompt | model | parser
poem_chain = poem_prompt | model | parser

# ---------------- RUNNABLE PARALLEL ---------------- #

parallel_chain = RunnableParallel(
    joke=joke_chain,
    fact=fact_chain,
    poem=poem_chain
)

# ---------------- INVOKE ---------------- #

result = parallel_chain.invoke({
    "topic": "Artificial Intelligence"
})

# ---------------- OUTPUT ---------------- #

print("\n===== JOKE =====\n")
print(result["joke"])

print("\n===== FACT =====\n")
print(result["fact"])

print("\n===== POEM =====\n")
print(result["poem"])