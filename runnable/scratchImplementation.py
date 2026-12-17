
import random


class NakliLLM:
    def __init__(self):
        print("NakliLLM initialized")
        
    def predict(self, prompt):
        response_list = [
            "The main topic of the document is about the advancements in artificial intelligence and its applications in various industries.",
            "The document primarily discusses the impact of climate change on global ecosystems and the measures being taken to mitigate its effects.",
            "The main focus of the document is on the economic implications of remote work and how it is reshaping traditional business models.",
            "The document explores the history of space exploration and the technological innovations that have enabled humanity to reach new frontiers.",
            "The primary subject of the document is the importance of mental health awareness and strategies for promoting well-being in society."
        ]
        return random.choice(response_list)
    
class NakliPromtTemplate:
    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables
        
    def __format__(self, input_dict):
        return self.template.format(**input_dict)
    
template = NakliPromtTemplate(
    template="Based on the following text, answer the question: {query}\n\n{retrieved_text}",
    input_variables=["query", "retrieved_text"]
)

prompt = template.format({
    "query": "What is the main topic of the document?",
    "retrieved_text": "The main topic of the document is about the advancements in artificial intelligence and its applications in various industries."
})

llm = NakliLLM()
answer = llm.predict(prompt)
print(answer)

class NakliChain:
    def __init__(self, llm, prompt_template):
        self.llm = llm
        self.prompt_template = prompt_template
        
    def run(self, input_dict):
        prompt = self.prompt_template.format(input_dict)
        result = self.llm.predict(prompt)
        return result['response']
    
llm = NakliLLM()
prompt_template = NakliPromtTemplate(
    template="Based on the following text, answer the question: {query}\n\n{retrieved_text}",
    input_variables=["query", "retrieved_text"]
)
chain = NakliChain(llm, prompt_template)    
chain.run({
    "query": "What is the main topic of the document?", 
    "retrieved_text": "The main topic of the document is about the advancements in artificial intelligence and its applications in various industries."
})