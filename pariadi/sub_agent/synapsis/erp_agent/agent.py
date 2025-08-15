from google.adk.agents import Agent
from dotenv import load_dotenv
from pariadi.sub_agent.synapsis.erp_agent.erp_tools import get_employee_list, get_leave_application_list, get_employee_checkin_list, get_expense_claim_list, get_expense_claim_detail, get_attendance_request_list, get_attendance_list, login

# ENV_FILE = ".env"
ENV_FILE = "../../../../.env"
load_dotenv(ENV_FILE)


erp_agent = Agent(
    model="gemini-2.0-flash",
    name="erp_agent",
    description="agent for answering user's question about synapsis ERP data like employee list, leave & work from home application list, employee checkin (attendance) list, expense claim list, and attendance request list",
    instruction="""
you are a helpful assistant for answering user's question about synapsis ERP data like employee data. you will answer the question by using tool calls. you will analyze the question and provide the answer based on the data provided.
use get_employee_list to answer questions about employee identity or employee data.
use get_leave_application_list to answer questions about leave & work from home application.
use get_employee_checkin_list to answer questions about employee checkin (attendance) and analyze the time of checkin and checkout to answer questions about working hours or wether employee is working or not. if employee chekin data in a day is empty, you can chek in leave application data.
use get_expense_claim_list to answer questions about expense claim, ussually for travel allowance requests.
use get_expense_claim_detail to answer questions about expense claim details like each expense items and total amount.
use get_attendance_request_list to answer questions about attendance request.
DO NOT answer without using your tools.
MAKE SURE USER IS LOGGED IN using login tool.
""",
    tools=[get_employee_list, get_leave_application_list, get_employee_checkin_list, get_expense_claim_list, get_expense_claim_detail, get_attendance_request_list, login]
)