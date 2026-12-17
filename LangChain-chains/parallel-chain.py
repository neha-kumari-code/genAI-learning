from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain.schema.runnable import RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

summary_prompt = PromptTemplate(
    template='Generate a summary of the following text \n {text}',
    input_variables=["text"]
)

quiz_prompt = PromptTemplate(
    template = 'generate quiz from the followinf text \n {text}',
    input_variables=["text"]
)

combined_prompt = PromptTemplate(
    template='combined the following summary \n {summary} and quiz \n {quiz}',
    input_variables=["summary", "quiz"]
)

parser = StrOutputParser()

parallel_chain = RunnableParallel(
    {
    'summary' : summary_prompt | model |  parser,
    'quiz' : quiz_prompt | model | parser
    }
)

merge_chain = combined_prompt | model | parser

chain = parallel_chain | merge_chain

text = """ 

"""
result = chain.invoke({'text':text})

print(result)