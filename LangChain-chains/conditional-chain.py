from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser
from pydantic import BaseModel, Field
from langchain_core.runnables import RunnableBranch, RunnableLambda
from typing import Literal
load_dotenv()
model = ChatOpenAI()
class Feedback(BaseModel):
    sentiment : Literal["positive", "negative"] = Field( description='sentiment of this feedback')

parser = StrOutputParser()
parser2 = PydanticOutputParser(pydantic_object=Feedback)

template = PromptTemplate(
    template =' Classify the following feedback as positive or negative \n {text} \n {format_instructions}',
    input_variables=["text"],
    partial_variables= {"format_instructions": parser2.get_format_instructions()}
)

posRes_template = PromptTemplate(
    template = 'generate a positive response to the following feedback \n {text}',
    input_variables=["text"]
)

negRes_template = PromptTemplate(
    template = 'generate a negative response to the following feedback \n {text}',
    input_variables=["text"]
)

classifier_chain = template | model | parser2
branch_chain = RunnableBranch(
    (lambda x: x.sentiment == 'positive', posRes_template | model | parser),
    (lambda x: x.sentiment == 'negative', negRes_template | model | parser),
    RunnableLambda(lambda x: "no response")
)

chain = classifier_chain | branch_chain

result = chain.invoke({'text':"I love this product, it works great!"})