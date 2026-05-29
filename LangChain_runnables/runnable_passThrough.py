from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableParallel,
    RunnablePassthrough
)
from dotenv import load_dotenv

load_dotenv()

# ---------------- MODEL ---------------- #

model = ChatGroq(
    model="llama-3.3-70b-versatile"
)

parser = StrOutputParser()

# ---------------- PROMPTS ---------------- #

joke_prompt = PromptTemplate(
    template="Write a joke about {topic}",
    input_variables=["topic"]
)

fact_prompt = PromptTemplate(
    template="Tell an interesting fact about {topic}",
    input_variables=["topic"]
)

# ---------------- CHAINS ---------------- #

joke_chain = joke_prompt | model | parser
fact_chain = fact_prompt | model | parser

# ---------------- PARALLEL ---------------- #

parallel_chain = RunnableParallel(
    original=RunnablePassthrough(),
    joke=joke_chain,
    fact=fact_chain
)

# ---------------- RUN ---------------- #

result = parallel_chain.invoke({
    "topic": "AI"
})

print(result)