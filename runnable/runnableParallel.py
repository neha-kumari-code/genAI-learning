from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

prompt1 = PromptTemplate(
    template = "write a tweet about this topic - {topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template = "write linkedIn post for this topic - {topic}",
    input_variables=["topic"]
)

parser = StrOutputParser()

chain = RunnableParallel({
    "tweet": RunnableSequence(prompt1, model, parser),
    "linkedInPost": RunnableSequence(prompt2, model, parser)
})

result = chain.invoke({"topic":"AI"})
print(result)
print(result["tweet"])
print(result["linkedInPost"])