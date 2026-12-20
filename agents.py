from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
import requests

@tool
def multiply(a: int,b:int)-> int:
    """Multiply two numbers.
    use this tool to multiply two numbers"""  ## docstring use to see what we done in this code 

    return a * b

@tool
def divide(a: int,b:int)-> int:
    """Divide two numbers.
    use this tool to divide two numbers"""  ## docstring use to see what we done in this code 

    return a / b

@tool
def add(a: int,b:int)-> int:
    """Add two numbers.
    use this tool to add two numbers"""  ## docstring use to see what we done in this code 

    return a + b

@tool
def subtract(a: int,b:int)-> int:
    """Subtract two numbers.
    use this tool to subtract two numbers"""  ## docstring use to see what we done in this code 

    return a - b

def get_weather(city: str):

    # Get city coordinates using Open-Meteo geocoding API
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_response = requests.get(
        geo_url,
        params={"name": city, "count": 1},
        timeout=15
    )

    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return {"error": f"City {city} not found"}

    location = geo_data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    # Fetch current weather
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_response = requests.get(
        weather_url,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,weather_code"
        },
        timeout=15
    )

    weather_data = weather_response.json()
    current = weather_data["current"]

    return {
        "city": city,
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "weather_code": current["weather_code"]
    }

llm = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash",
    api_key="",
    temperature=0,

)

agent=create_agent(
    model=llm,
    tools=[multiply,divide,add,subtract],
    system_prompt=""" 
    you are a helpful mathematical assistant.
    use the add tool whenever
    a user asks you to add numbets.
    
    Explain your answer clearly."""

)

response = agent.invoke({
    "messages": [
        {
            "role" : "user",
            "content" : "What is 125 and 5?"

        }
    ]
})

print(response["messages"][-1].content[0]['text'])