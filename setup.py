import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Ask the user for their weather-related query
user_query = input("Enter your weather question: ")

# Initialize the client — it automatically reads the OPENAI_API_KEY
client = OpenAI()



try:
    # Send the user query to the model
    response = client.responses.create(
        model="gpt-4o-mini",
        input=[
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": user_query}
                ],
            }
        ],
        tools=[
            {
                "type": "mcp",
                "server_url": "https://mcp.api.xweather.com/mcp",
                "server_label": "xweather",
                "authorization": os.environ["XWEATHER_API_KEY"],
                "allowed_tools": [
                    "xweather_get_current_weather",
                    "xweather_get_weather_forecast",
                    "xweather_get_air_quality",         # Added for AQI
                    "xweather_get_historical_weather",  # Added for past data
                    "xweather_get_tide_forecast",       # Added for tides
                    "xweather_get_wildfire_risk",        # Added for wildfire 
                    "xweather_get_closest_lightning_strike",  # Added for single strike detection
                    "xweather_get_lightning_strikes_in_area"  # Added for storm intensity
                
                ]
            }
        ],
    )

    # Print the natural language answer on success
    print("\n--- Success ---")
    print("Your question:", user_query)
    print("AI Answer:", response.output_text)

except Exception as e:
    # Handle potential errors
    print("\n--- An Error Occurred ---")
    print(f"Failed to get a response: {e}")
