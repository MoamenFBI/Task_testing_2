import requests


class EmployeeRepository:
    def __init__(self, base_url="https://api.example.com"):
        self.base_url = base_url
    
    def get_employees(self):
        """
        Fetches employees from the API and returns them as a list of dictionaries.
        In a real implementation, this would make an actual API call.
        """
        response = requests.get(f"{self.base_url}/employees")
        response.raise_for_status()  # Raises an exception for bad status codes
        return response.json()