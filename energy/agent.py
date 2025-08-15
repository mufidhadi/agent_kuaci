from google.adk.agents import Agent
from dotenv import load_dotenv
import requests

# ENV_FILE = ".env"
# # ENV_FILE = "../../../../.env"
# load_dotenv(ENV_FILE)

def get_token() -> str:
    """
    get token for authentication

    Returns:
        str: token for authentication
    """
    login_url = 'http://103.146.203.110:3000/api/auth/login'
    payload = {"email":"admin@gmail.com","password":"password"}
    headers = {'Content-Type': 'application/json'}
    response = requests.post(login_url, json=payload, headers=headers)
    print(f"🔍 Fetching token from {login_url}")
    print(f"🖨️ result ", response)
    if response.status_code == 200:
        # get token from response cookie
        token = response.cookies.get('token')
        print(f"🔬 Token: {token}")
        return token
    else:
        print(f"Error fetching token: {response.status_code} - {response.text}")
    return None

def get_power() -> dict:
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
    token = get_token()
    if not token:
        print("Failed to get token, cannot fetch power data.")
        return data
    url = 'http://103.146.203.110:3000/api/dashboard/overall-power-stats?'
    # add token to 
    headers = {
        'Content-Type': 'application/json',
        'Cookie': f'token={token}'
    }
    response = requests.request("GET", url, headers=headers)
    print(f"🔍 Fetching data from {url}")
    print(f"🖨️ result ", response)
    if response.status_code == 200:
        result = response.json()
        print(f"🔬 Response: {result}")
        data = response.json()["data"]
        return data
    else:
        print(f"Error fetching data: {response.status_code} - {response.text}")
    return data



root_agent = Agent(
    model="gemini-2.0-flash",
    name="machvory_agent",
    description="agent for answering user's question about injection molding machine power consumtion data",
    instruction="""
you are a helpful assistant for answering user's question about injection molding machine power consumtion data. you can get the overall power consumption data from get_power function
""",
    tools=[get_power],
)