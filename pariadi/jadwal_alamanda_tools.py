import csv
import requests

def get_alamanda_office_schedule() -> dict:
    """
    Fetches employee shift schedule data to work in the Alamanda office from google spreadsheet.

    Returns:
        dict: A dictionary containing the status, message, and data of the schedule.
              - status (str): 'success' or 'error'
              - message (str): A message indicating the result of the operation
              - data (list): A list of dictionaries, each containing schedule details
                             - start (str): Start date
                             - end (str): End date
                             - name (str): Name of the employee
    """
    result = {
        "status": "success",
        "message": "berhasil mendapatkan jadwal shift kantor alamanda",
        "data": []
    }

    try:
        url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vRDq2ZbvUTpkX409tnasm5x8MhQqfmCEUkJqrm8CeYNPg7-_ZsoKJjQ_YG4oc0aOgBB2AuaYtz3zJB4/pub?gid=184403560&single=true&output=csv'
        response = requests.get(url)
        response.raise_for_status()
        reader = csv.reader(response.text.splitlines())

        for i, row in enumerate(reader, 1):
            if i >= 5:
                result["data"].append({
                    'start': row[1],
                    'end': row[2],
                    'name': row[3]
                })

    except requests.exceptions.RequestException as e:
        result["status"] = "error"
        result["message"] = f"gagal mendapatkan jadwal shift kantor alamanda: {str(e)}"
    except Exception as e:
        result["status"] = "error"
        result["message"] = f"terjadi kesalahan: {str(e)}"

    return result

if __name__ == '__main__':
    print(get_alamanda_office_schedule())