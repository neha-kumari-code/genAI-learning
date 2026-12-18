from langchain_community.document_loaders import WebBaseLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

llm = ChatGoogleGenerativeAI(
     model="gemini-3.5-flash-lite"
)

prompt = PromptTemplate(
    template = 'Answer the following question - {question} from the following text - {text}',
    input_variables=["question","text"]
)

parser = StrOutputParser()

url = 'https://en.wikipedia.org/wiki/Web_page'
loader = WebBaseLoader(url)

docs = loader.load()

chain = prompt | llm | parser

result = chain.invoke({
    'question':'what is this docs about',
    'text':docs[0].page_content
})

print(result)