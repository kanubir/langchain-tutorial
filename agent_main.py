import os
import requests

from secret_key import openai_api_key
from langchain.agents import create_agent

# ---------------------------------------------------------
# OpenAI API Key
# ---------------------------------------------------------
os.environ["OPENAI_API_KEY"] = openai_api_key

# ---------------------------------------------------------
# Weather Condition Mapping
# ---------------------------------------------------------
weather_conditions = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Snow fall",
    80: "Rain showers",
    95: "Thunderstorm"
}

# ---------------------------------------------------------
# Tool 1 - Current Weather
# ---------------------------------------------------------
def get_current_weather(city: str) -> str:
    """Get current weather details for a city."""

    geo_url = (
        f"https://geocoding-api.open-meteo.com/v1/search"
        f"?name={city}&count=1"
    )

    geo_data = requests.get(geo_url).json()

    if "results" not in geo_data:
        return f"Could not find city: {city}"

    location = geo_data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]
    city_name = location["name"]
    country = location["country"]

    weather_url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&current=temperature_2m,apparent_temperature,"
        "relative_humidity_2m,weather_code,"
        "wind_speed_10m,uv_index"
    )

    weather_data = requests.get(weather_url).json()
    current = weather_data["current"]

    temperature = current["temperature_2m"]
    feels_like = current["apparent_temperature"]
    humidity = current["relative_humidity_2m"]
    wind = current["wind_speed_10m"]
    uv = current["uv_index"]
    code = current["weather_code"]

    condition = weather_conditions.get(code, "Unknown")

    return (
        f"Current weather in {city_name}, {country}:\n"
        f"Condition: {condition}\n"
        f"Temperature: {temperature}°C\n"
        f"Feels like: {feels_like}°C\n"
        f"Humidity: {humidity}%\n"
        f"Wind speed: {wind} km/h\n"
        f"UV index: {uv}"
    )

# ---------------------------------------------------------
# Tool 2 - 7 Day Forecast
# ---------------------------------------------------------
def get_weekly_forecast(city: str) -> str:
    """Get 7-day weather forecast for a city."""

    geo_url = (
        f"https://geocoding-api.open-meteo.com/v1/search"
        f"?name={city}&count=1"
    )

    geo_data = requests.get(geo_url).json()

    if "results" not in geo_data:
        return f"Could not find city: {city}"

    location = geo_data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]
    city_name = location["name"]
    country = location["country"]

    forecast_url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&daily=weather_code,temperature_2m_max,temperature_2m_min"
        "&timezone=auto"
    )

    forecast_data = requests.get(forecast_url).json()
    daily = forecast_data["daily"]

    response = [f"7-Day Forecast for {city_name}, {country}:\n"]

    for i in range(len(daily["time"])):
        date = daily["time"][i]
        max_temp = daily["temperature_2m_max"][i]
        min_temp = daily["temperature_2m_min"][i]
        code = daily["weather_code"][i]

        condition = weather_conditions.get(code, "Unknown")

        response.append(
            f"{date}: {condition}, "
            f"Min {min_temp}°C / Max {max_temp}°C"
        )

    return "\n".join(response)

# ---------------------------------------------------------
# Tool 3 - Clothing Recommendation
# ---------------------------------------------------------
def recommend_clothing(temperature: float) -> str:
    """Recommend clothing based on temperature."""

    if temperature <= 0:
        return "Wear a heavy winter jacket, gloves, scarf, and boots."

    elif temperature <= 10:
        return "Wear a jacket or hoodie."

    elif temperature <= 20:
        return "Light sweater or full sleeves should be fine."

    elif temperature <= 30:
        return "T-shirt and comfortable clothing recommended."

    else:
        return "Very hot weather. Wear light breathable clothes and stay hydrated."

# ---------------------------------------------------------
# Tool 4 - Currency Converter
# ---------------------------------------------------------
def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
    """Convert one currency to another."""

    url = (
        f"https://api.frankfurter.app/latest"
        f"?amount={amount}"
        f"&from={from_currency.upper()}"
        f"&to={to_currency.upper()}"
    )

    data = requests.get(url).json()

    if "rates" not in data:
        return "Currency conversion failed."

    converted_amount = list(data["rates"].values())[0]

    return (
        f"{amount} {from_currency.upper()} = "
        f"{converted_amount:.2f} {to_currency.upper()}"
    )

# ---------------------------------------------------------
# Create Agent
# ---------------------------------------------------------
agent = create_agent(
    model="openai:gpt-5.5",
    tools=[
        get_current_weather,
        get_weekly_forecast,
        recommend_clothing,
        convert_currency
    ],
    system_prompt="""
    You are an AI Travel Assistant.

    Your responsibilities:
    - Use the appropriate tools only. Don't make up information. Don't use external knowledge. Only use the tools provided.
    - Answer weather-related questions.
    - Provide travel/weather suggestions.
    - Combine multiple tools if required.
    - Provide answer in plain text format only. Remove any markdown formatting.

    Examples:
    - Weather questions → use weather tools.
    - Clothing suggestions → use clothing recommendation tool.
    - Currency questions → use currency converter.

    Be concise, helpful, and conversational.
    """,
)

# ---------------------------------------------------------
# Chat Loop
# ---------------------------------------------------------
print("AI Travel Assistant is ready!")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("Ask anything related to travel/weather: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        }
    )

    print("\nAnswer:\n")
    print(result["messages"][-1].text)
    print("\n" + "-" * 60 + "\n")