from google.adk.agents.llm_agent import Agent
# Mock tool implementation
from datetime import datetime
import pytz  # pip install pytz

def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city."""
    city_timezones = {
        "Lahore": "Asia/Karachi",
        "Karachi": "Asia/Karachi",
        "New York": "America/New_York",
        "London": "Europe/London",
        # add more cities as needed
    }
    
    tz_name = city_timezones.get(city)
    if not tz_name:
        return {"status": "error", "message": f"Time zone for {city} not found."}
    
    tz = pytz.timezone(tz_name)
    time_str = datetime.now(tz).strftime("%I:%M %p")
    return {"status": "success", "city": city, "time": time_str}


root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description="Tells the current time in a specified city.",
    instruction="You are a helpful assistant that tells the current time in cities. Use the 'get_current_time' tool for this purpose.",
    tools=[get_current_time],
)