from dotenv import load_dotenv
import os
import requests
import json

# ENV_FILE = ".env"
ENV_FILE = "../.env"
load_dotenv(ENV_FILE)

login_cookies = ''

def login(username: str, password: str) -> dict:
    """Logins to the ERP system using the provided username and password.

    Args:
        username (str): The username to use for login.
        password (str): The password to use for login.

    Returns:
        dict: A dictionary containing the status, message, and login cookies of the login operation.
    """
    result = {
        "status": "Failed",
        "message": "gagal login",
    }
    url = 'https://erp.synapsis.id/api/method/login'
    headers = {
        'Content-Type': 'application/json'
    }
    payload = {
        "usr": username,
        "pwd": password
    }
    try:
        response = requests.request("POST", url, headers=headers, data=json.dumps(payload))
        if response.status_code == 200:
            result["status"] = "success"
            result["message"] = "berhasil login"
            result['login_cookies'] = response.cookies.get_dict()
            login_cookies = response.cookies.get_dict()
        else:
            result["status"] = "error"
            result["message"] = "gagal login"
            # print('response.text:', response.text)
            # print('response.status_code:', response.status_code)
            # print('payload:', payload)
            # print('headers:', headers)
    except Exception as e:
        # print('Exception:', e)
        pass
    return result

def get_login_cookies() -> dict:
    global login_cookies
    if login_cookies == '':
        result = login()
        if result["status"] == "success":
            login_cookies = result['login_cookies']
        else:
            raise Exception(result["message"])
    return login_cookies

def get_employee_list(login_cookies: dict) -> dict:
    """Fetches the list of employees from the ERP system.

    Args:
        login_cookies (dict): The login cookies obtained from the login operation.

    Returns:
        dict: A dictionary containing the status, message, and data of the employee list.
              - status (str): 'success' or 'error'
              - message (str): A message indicating the result of the operation
              - data (list): A list of dictionaries, each containing employee details
                             - name (str): Employee ID (NIK)
                             - employee_name (str): Employee name
                             - gender (str): Employee gender
                             - date_of_birth (str): Employee date of birth
                             - date_of_joining (str): Employee date of joining
                             - designation (str): Employee designation or role
    """
    result = {
        "status": "success",
        "message": "berhasil mendapatkan daftar karyawan",
        "data": []
    }
    url = "https://erp.synapsis.id/api/resource/Employee?fields=[\"name\",\"employee_name\",\"gender\",\"date_of_birth\",\"date_of_joining\",\"designation\"]"
    # cookies = get_login_cookies()
    if login_cookies is None:
        result["status"] = "error"
        result["message"] = "silahkan login terlebih dahulu"
        return result
    cookies = login_cookies
    response = requests.request("GET", url, cookies=cookies)
    if response.status_code == 200:
        result["data"] = response.json()["data"]
    else:
        result["status"] = "error"
        result["message"] = "gagal mendapatkan daftar karyawan"
    return result

def get_leave_application_list(login_cookies: dict) -> dict:
    """Fetches the list of leave applications and work from home requests from the ERP system.

    Args:
        login_cookies (dict): The login cookies obtained from the login operation.

    Returns:
        dict: A dictionary containing the status, message, and data of the leave applications.
              - status (str): 'success' or 'error'
              - message (str): A message indicating the result of the operation
              - data (list): A list of dictionaries, each containing leave application details
                             - name (str): Leave application ID
                             - employee_name (str): Employee name
                             - from_date (str): Start date of leave or work from home
                             - to_date (str): End date of leave or work from home
                             - leave_type (str): Type of leave or work from home
                             - status (str): Approval status (open, approved, rejected)
                             - leave_approver_name (str): Name of the leave approver
    """
    result = {
        "status": "success",
        "message": "berhasil mendapatkan daftar cuti",
        "data": []
    }
    url = "https://erp.synapsis.id/api/resource/Leave Application?fields=[\"name\",\"employee_name\",\"from_date\",\"to_date\",\"leave_type\",\"status\",\"leave_approver_name\"]&order_by=from_date desc"
    if login_cookies is None:
        result["status"] = "error"
        result["message"] = "silahkan login terlebih dahulu"
        return result
    cookies = login_cookies
    response = requests.request("GET", url, cookies=cookies)
    if response.status_code == 200:
        result["data"] = response.json()["data"]
    else:
        result["status"] = "error"
        result["message"] = "gagal mendapatkan daftar cuti"
    return result

def get_employee_checkin_list(login_cookies: dict) -> dict:
    """Fetches the list of employee check-ins (attendance) from the ERP system.

    Note: Working hours at Synapsis are either check-in at 8 AM and check-out at 5 PM, or check-in at 9 AM and check-out at 6 PM.

    Args:
        login_cookies (dict): The login cookies obtained from the login operation.

    Returns:
        dict: A dictionary containing the status, message, and data of the employee check-ins.
              - status (str): 'success' or 'error'
              - message (str): A message indicating the result of the operation
              - data (list): A list of dictionaries, each containing check-in details
                             - name (str): Check-in ID
                             - employee_name (str): Employee name
                             - time (str): Time of check-in or check-out
                             - log_type (str): Type of log (checkin or checkout)
                             - lokasi_kerja (str): Employee's work location
    """
    result = {
        "status": "success",
        "message": "berhasil mendapatkan daftar checkin",
        "data": []
    }
    url = "https://erp.synapsis.id/api/resource/Employee Checkin?fields=[\"name\",\"employee_name\",\"time\",\"log_type\",\"lokasi_kerja\"]&order_by=time desc"
    if login_cookies is None:
        result["status"] = "error"
        result["message"] = "silahkan login terlebih dahulu"
        return result
    cookies = login_cookies
    response = requests.request("GET", url, cookies=cookies)
    if response.status_code == 200:
        result["data"] = response.json()["data"]
    else:
        result["status"] = "error"
        result["message"] = "gagal mendapatkan daftar checkin"
    return result

def get_expense_claim_list(login_cookies: dict) -> dict:
    """Fetches the list of expense claims submitted by employees, typically for travel allowance requests.

    Args:
        login_cookies (dict): The login cookies obtained from the login operation.

    Returns:
        dict: A dictionary containing the status, message, and data of the expense claims.
              - status (str): 'success' or 'error'
              - message (str): A message indicating the result of the operation
              - data (list): A list of dictionaries, each containing expense claim details
                             - name (str): Expense claim ID
                             - title (str): Title of the expense claim (usually the employee's name)
                             - employee_name (str): Name of the employee who submitted the claim
                             - owner (str): Email of the employee who submitted the claim
                             - posting_date (str): Date the claim was submitted
                             - status (str): Status of the expense claim
                             - grand_total (float): Total amount of the expense claim (in IDR)
                             - workflow_state (str): Workflow state of the approval process
    """
    result = {
        "status": "success",
        "message": "berhasil mendapatkan daftar expense claim",
        "data": []
    }
    url = "https://erp.synapsis.id/api/resource/Expense Claim?fields=[\"name\",\"title\",\"employee_name\",\"owner\",\"posting_date\",\"status\",\"grand_total\",\"workflow_state\"]&order_by=posting_date desc"
    if login_cookies is None:
        result["status"] = "error"
        result["message"] = "silahkan login terlebih dahulu"
        return result
    cookies = login_cookies
    response = requests.request("GET", url, cookies=cookies)
    if response.status_code == 200:
        result["data"] = response.json()["data"]
    else:
        result["status"] = "error"
        result["message"] = "gagal mendapatkan daftar expense claim"
    return result

def get_expense_claim_detail(name: str, login_cookies: dict) -> dict:
    """Fetches the details of an expense claim submitted by an employee.

    Args:
        name (str): The name (expense claim ID) of the expense claim to fetch details for.
        login_cookies (dict): The login cookies obtained from the login operation.

    Returns:
        dict: A dictionary containing the status, message, and data of the expense claim details.
            - status (str): 'success' or 'error'
            - message (str): A message indicating the result of the operation
            - data (dict): A dictionary containing expense claim details
    """
    result = {
        "status": "success",
        "message": "berhasil mendapatkan detail expense claim",
        "data": []
    }
    url = f"https://erp.synapsis.id/api/resource/Expense Claim/{name}"
    if login_cookies is None:
        result["status"] = "error"
        result["message"] = "silahkan login terlebih dahulu"
        return result
    cookies = login_cookies
    response = requests.request("GET", url, cookies=cookies)
    if response.status_code == 200:
        result["data"] = response.json()["data"]
    else:
        result["status"] = "error"
        result["message"] = "gagal mendapatkan detail expense claim"
    return result

def get_attendance_request_list(login_cookies: dict) -> dict:
    """Fetches the list of attendance requests submitted by employees.

    Args:
        login_cookies (dict): The login cookies obtained from the login operation.

    Returns:
        dict: A dictionary containing the status, message, and data of the attendance requests.
              - status (str): 'success' or 'error'
              - message (str): A message indicating the result of the operation
              - data (list): A list of dictionaries, each containing attendance request details
                             - name (str): Attendance request ID
                             - employee_name (str): Name of the employee who submitted the request
                             - from_date (str): Start date of the attendance request
                             - to_date (str): End date of the attendance request
                             - reason (str): Reason for the attendance request
                             - docstatus (str): Status of the attendance request (draft or submitted)
    """
    result = {
        "status": "success",
        "message": "berhasil mendapatkan daftar permohonan absensi",
        "data": []
    }
    url = "https://erp.synapsis.id/api/resource/Attendance Request?fields=[\"name\",\"employee_name\",\"from_date\",\"to_date\",\"reason\",\"docstatus\"]&order_by=from_date desc"
    if login_cookies is None:
        result["status"] = "error"
        result["message"] = "silahkan login terlebih dahulu"
        return result
    cookies = login_cookies
    response = requests.request("GET", url, cookies=cookies)
    if response.status_code == 200:
        result["data"] = response.json()["data"]
        # loop through data and docstatus = 0 to 'draft' and docstatus = 1 to 'submitted'
        for i in range(len(result["data"])):
            if result["data"][i]["docstatus"] == 0:
                result["data"][i]["docstatus"] = "draft"
            elif result["data"][i]["docstatus"] == 1:
                result["data"][i]["docstatus"] = "submitted"
    else:
        result["status"] = "error"
        result["message"] = "gagal mendapatkan daftar permohonan absensi"
    return result

def get_attendance_list(status:str, login_cookies: dict) -> dict:
    """Fetches the list of employee attendance report made that by HR from the ERP system.

    Args:
        status (str): attendance report status to filter. use 'all' as default. ('all','On Leave','Absent')
        login_cookies (dict): The login cookies obtained from the login operation.

    Returns:
        dict: A dictionary containing the status, message, and data of the employee check-ins.
              - status (str): 'success' or 'error'
              - message (str): A message indicating the result of the operation
              - data (list): A list of dictionaries, each containing check-in details
                             - name (str): Check-in ID
                             - employee_name (str): Employee name
                             - attendance_date (str): Employee attendace date
                             - working_hours (float): Employee working hour that day
                             - in_time (str): Time of check-in
                             - out_time (str): Time of check-out
                             - status (str): Attendance status that day
                             - leave_type (str): Leave type if attendance status is "on leave"
    """
    result = {
        "status": "success",
        "message": "berhasil mendapatkan daftar attendance report",
        "data": []
    }
    url = "https://erp.synapsis.id/api/resource/Attendance/?fields=[\"name\",\"employee_name\",\"attendance_date\",\"working_hours\",\"in_time\",\"out_time\",\"status\",\"leave_type\"]&order_by=attendance_date desc"
    if status != 'all':
        url += f"&filters=[[\"status\",\"=\",\"{status}\"]]"
    if login_cookies is None:
        result["status"] = "error"
        result["message"] = "silahkan login terlebih dahulu"
        return result
    cookies = login_cookies
    response = requests.request("GET", url, cookies=cookies)
    if response.status_code == 200:
        result["data"] = response.json()["data"]
    else:
        result["status"] = "error"
        result["message"] = "gagal mendapatkan daftar attendance report"
    return result

if __name__ == '__main__':
    print(login(
        os.getenv("ERP_USERNAME"),
        os.getenv("ERP_PASSWORD")
    ))