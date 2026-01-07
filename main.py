from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model="qwen2.5-coder:1.5b")

template = """ 
you are an expert in answering questions about a pizza restaurant. 

Here are some relevant reviews: {reviews}

Here is the question you need to answer: {question}

Please provide your answer based on the information provided

"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    print("\n\n-----------------------------")
    question = input("Enter your question (q to quit): ")
    print("\n\n")
    if question.lower() == 'q':
        break


    reviews = retriever.invoke(question)
    result = chain.invoke({"reviews":reviews, "question": question})

    print(result)  

