from abc import ABC, abstractmethod
from random import random

class Runnable(ABC):
    @abstractmethod
    def invoke(input_data):
        pass
    
class NakliLLM(Runnable):
    def __init__(self):
        print("NakliLLM initialized")
        
    def invoke(self, prompt):
        response_list = [
            "The main topic of the document is about the advancements in artificial intelligence and its applications in various industries.",
            "The document primarily discusses the impact of climate change on global ecosystems and the measures being taken to mitigate its effects.",
            "The main focus of the document is on the economic implications of remote work and how it is reshaping traditional business models.",
            "The document explores the history of space exploration and the technological innovations that have enabled humanity to reach new frontiers.",
            "The primary subject of the document is the importance of mental health awareness and strategies for promoting well-being in society."
        ]
        return random.choice(response_list)
    
    def predict(self, prompt):
        return "this method is going to be deprecated in NakliLLM. Please use the invoke method instead."
    
class NakliPromptTemplate:
    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables
        
    def __invoke__(self, input_dict):
        return self.template.format(**input_dict)
    
    def __format__(self, input_dict):
        return self.template.format(**input_dict)
    
class RunnableConnector(Runnable):
    def __init__(self, runnable_list):
        self.runnable_list = runnable_list
        
    def invoke(self, input_data):
        for runnable in self.runnable_list:
            input_data = runnable.invoke(input_data)
        return input_data

class NakliOutputParser(Runnable):
    def __init__(self):
        pass
    def invoke(self, input_data):
        return input_data['response']

template = NakliPromptTemplate(
    template="Based on the following text, answer the question: {query}\n\n{retrieved_text}",
    input_variables=["query", "retrieved_text"]
)
llm = NakliLLM()
parser = NakliOutputParser()

chain = RunnableConnector([template, llm, parser]) 

result = chain.invoke({
    "query": "What is the main topic of the document?",
    "retrieved_text": "The main topic of the document is about the advancements in artificial intelligence and its applications in various industries."
})
print(result)

# combining two runnables into one chain and invoking it with input data. 

template1 = NakliPromptTemplate(
    template = "base on the given topic , generate a joke ${topic}",
    input_variables = ["topic"]
)
template2 = NakliPromptTemplate(
    template = "explain the folloeing joke ${response}",
    input_variables = ["response"]
)
    
chain1 = RunnableConnector([template1, llm])
chain2 = RunnableConnector([template2, llm, parser])

final_chain = RunnableConnector([chain1, chain2])

final_chain.invoke({'topic':'cricket'})