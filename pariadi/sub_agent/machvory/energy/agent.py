from google.adk.agents import Agent
from dotenv import load_dotenv
import requests

# ENV_FILE = ".env"
ENV_FILE = "../../../../.env"
load_dotenv(ENV_FILE)

def get_power():
    """
    get overall power consumption data from injection molding machine

    Returns:
        dict: overall power consumption data
    """
    data = {
        "total_energy_kwh": 0.00,
        "peak_load_kw": 0.00,
        "peak_load_machine_name": "",
        "cost": 0.00,
        "co2_emission": 0.00,
    }
    url = 'http://103.146.203.110:3000/api/dashboard/overall-power-stats?'
    response = requests.get(url)
    if response.status_code == 200:
        result = response.json()
        data = result.get('data', data)
    else:
        print(f"Error fetching data: {response.status_code} - {response.text}")
    return data



machvory_agent = Agent(
    model="gemini-2.0-flash",
    name="machvory_agent",
    description="agent for answering user's question about injection molding machine power consumtion data",
    instruction="""
you are a helpful assistant for answering user's question about injection molding machine power consumtion data. you can get the overall power consumption data from get_power function
""",
    tools=[get_power],
)