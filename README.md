# Time Agent with Google ADK

A simple conversational agent built with Google's Agent Development Kit (ADK) that provides current time information for various cities around the world.

## Features

- 🕐 Get current time in multiple cities
- 🌍 Supports major cities with automatic timezone detection
- 🤖 Powered by Google's Gemini 2.5 Flash model
- 💬 Natural language interaction

## Prerequisites

- Python 3.7+
- Google ADK library
- pytz library

## Installation

1. Install required dependencies:

```bash
pip install pytz
pip install google-adk  # or the appropriate Google ADK package
```

2. Set up Google ADK credentials (follow [Google ADK documentation](https://cloud.google.com/))

## Usage

```python
from google.adk.agents.llm_agent import Agent
from datetime import datetime
import pytz

# Import the agent configuration
from your_file import root_agent

# Use the agent
response = root_agent.chat("What time is it in New York?")
print(response)
```

## Supported Cities

Currently configured cities include:
- **Pakistan**: Lahore, Karachi
- **United States**: New York
- **United Kingdom**: London

### Adding More Cities

To add more cities, update the `city_timezones` dictionary in the `get_current_time` function:

```python
city_timezones = {
    "Lahore": "Asia/Karachi",
    "Karachi": "Asia/Karachi",
    "New York": "America/New_York",
    "London": "Europe/London",
    "Tokyo": "Asia/Tokyo",  # Add new city
    "Paris": "Europe/Paris",  # Add new city
}
```

Find valid timezone names in the [IANA Time Zone Database](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones).

## How It Works

1. **Agent Configuration**: The agent is configured with Gemini 2.5 Flash model for natural language understanding
2. **Tool Function**: `get_current_time()` maps city names to their respective timezones
3. **Time Retrieval**: Uses `pytz` to get accurate current time based on timezone
4. **Response Format**: Returns time in 12-hour format (e.g., "02:30 PM")

## Function Reference

### `get_current_time(city: str) -> dict`

Returns the current time for a specified city.

**Parameters:**
- `city` (str): Name of the city (case-sensitive)

**Returns:**
- Success: `{"status": "success", "city": str, "time": str}`
- Error: `{"status": "error", "message": str}`

**Example:**
```python
result = get_current_time("London")
# Returns: {"status": "success", "city": "London", "time": "03:45 PM"}
```

## Example Interactions

```
User: "What's the time in Lahore?"
Agent: "The current time in Lahore is 08:30 PM"

User: "Tell me the time in New York and London"
Agent: [Uses tool twice to get both times]
```

## Error Handling

The agent gracefully handles unknown cities:
```python
get_current_time("Unknown City")
# Returns: {"status": "error", "message": "Time zone for Unknown City not found."}
```

## Limitations

- City names must match exactly (case-sensitive)
- Limited to pre-configured cities
- Requires active internet connection for Google ADK


## Contributing

To contribute:
1. Fork the repository
2. Add more cities or features
3. Submit a pull request

## Support

For issues with:
- **Google ADK**: Refer to [Google ADK Documentation](https://cloud.google.com/)
- **Timezone data**: Check [pytz documentation](https://pypi.org/project/pytz/)

---

**Note**: Make sure to configure your Google ADK credentials properly before running the agent.
