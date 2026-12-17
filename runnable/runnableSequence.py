from langchain_openai import ChatOpenAI
from dotenv import load_dontenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
load_dontenv()

model = ChatOpenAI()

prompt1 = PromptTemplate(
    template = "write a joke on this topic - {topic}",
    input_variables=["topic"]
)

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template = "explain the following joke - {joke}",
    input_variables=["joke"]
)

chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)

chain.invoke({"topic":"AI"})