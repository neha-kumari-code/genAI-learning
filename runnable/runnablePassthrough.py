from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI()

prompt1 = PromptTemplate(
    template = "write a joke on this topic -{topic}",
    input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template = "explain the follwing joke - {joke}",
    input_variables=["joke"]
)

parser = StrOutputParser()

joke_gen_chain = RunnableSequence(prompt1, model, parser)

final_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnableSequence(prompt2, model, parser)
})

result = final_chain.invoke({
    'topic':'cricket'
})