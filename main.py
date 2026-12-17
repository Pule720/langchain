from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv
from langchain.messages import HumanMessage
from langchain_tavily import TavilySearch


load_dotenv()


llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')
agent = create_agent(model=llm, tools=[TavilySearch()])
response = agent.invoke({'messages': [HumanMessage('Give me top 3 AI Engineering jobs in Joburg')]})

def main():
    print('Hello World')
    print(response['messages'][-1].text)



if __name__ == "__main__":
    main()