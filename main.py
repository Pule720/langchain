from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv
from langchain.messages import HumanMessage
from langchain_tavily import TavilySearch


load_dotenv()
tavily_search = TavilySearch()
# defining some tools

@tool
def search_object(query: str) -> str:
    """
    This method is for searching the weather

    Args:
        query: the searchable query

    Return:
        Result: the result of the search
    """
    result = tavily_search.invoke(query)

    return result


llm = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')
agent = create_agent(model=llm, tools=[search_object])
search = input("Enter what you'd like to search: ")
response = agent.invoke({'messages': [HumanMessage(search)]})

def main():
    print('Hello World')
    print(response['messages'][-1].text)



if __name__ == "__main__":
    main()