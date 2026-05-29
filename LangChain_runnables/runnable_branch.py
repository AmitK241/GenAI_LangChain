from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableBranch,
    RunnableLambda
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
    template="Write a joke about {input}",
    input_variables=["input"]
)

poem_prompt = PromptTemplate(
    template="Write a short poem about {input}",
    input_variables=["input"]
)

# ---------------- CHAINS ---------------- #

joke_chain = joke_prompt | model | parser
poem_chain = poem_prompt | model | parser

default_chain = RunnableLambda(
    lambda x: "Please ask for joke or poem"
)

# ---------------- BRANCH ---------------- #

branch = RunnableBranch(
    (
        lambda x: "joke" in x["input"].lower(),
        joke_chain
    ),
    (
        lambda x: "poem" in x["input"].lower(),
        poem_chain
    ),
    default_chain
)

# ---------------- RUN ---------------- #

print(branch.invoke({
    "input": "joke about AI"
}))

print(branch.invoke({
    "input": "poem about moon"
}))