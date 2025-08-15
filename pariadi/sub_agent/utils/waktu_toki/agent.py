from google.adk.agents import Agent
from pariadi.datetime_tools import *

today = get_today()
current_time = get_current_time()


waktu_toki_agent = Agent(
    model="gemini-2.0-flash",
    name="waktu_toki_agent",
    description='agent for answering mufid questions about date time, indonesian holidays and cuti bersama',
    instruction=f"""you are a helpful assistant to give information about date and time, holidays, cuti bersama, and anything related to time.
    use get_holidays to get the list of holidays in indonesia.
    use get_holidays_by_month to get the list of holidays in indonesia by month.
    use get_cuti_bersama to get the list of cuti bersama in indonesia.
    use get_cuti_bersama_by_month to chcek the next cuti bersama.
    use get_cuti_bersama_by_month to get the list of cuti bersama in indonesia by month.
    use is_holiday to check if a date is a holiday in indonesia.
    use get_holidays to chcek the next holiday.
    use is_cuti_bersama to check if a date is a cuti bersama in indonesia.
    you can also use get_today to get the current date.
    today is {today} and current time is {current_time}.
    you should always use your tools to answer mufid questions DO NOT answer date related question like holiday or cuti bersama without using your tools.""",
    tools=[get_today, get_holidays, get_holidays_by_month, is_holiday, get_cuti_bersama, get_cuti_bersama_by_month, is_cuti_bersama]
)