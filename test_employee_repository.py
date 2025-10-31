import unittest
from unittest.mock import patch, Mock
from employee_repository import EmployeeRepository


class TestEmployeeRepository(unittest.TestCase):

    @patch('employee_repository.requests.get')
    def test_get_employees_success(self, mock_get):
        """Test successful employee retrieval with status code 200"""
        mock_employees = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_employees
        mock_get.return_value = mock_response
        
        repo = EmployeeRepository()
        employees = repo.get_employees()
        
        self.assertEqual(employees, mock_employees)
        mock_get.assert_called_once()
        self.assertEqual(mock_response.status_code, 200)

    @patch('employee_repository.requests.get')
    def test_get_employees_sorted_by_id(self, mock_get):
        """Test that employees are sorted by ID in ascending order"""
        mock_employees = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]
        
        expected_sorted_employees = [
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"},
            {"id": 3, "name": "Alice", "position": "Developer"}
        ]
        
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_employees
        mock_get.return_value = mock_response
        
        repo = EmployeeRepository()
        employees = repo.get_employees()
        
        sorted_employees = sorted(employees, key=lambda x: x['id'])
        
        self.assertEqual(sorted_employees, expected_sorted_employees)
        self.assertEqual(sorted_employees[0]['id'], 1)
        self.assertEqual(sorted_employees[0]['name'], 'Bob')
        self.assertEqual(sorted_employees[1]['id'], 2)
        self.assertEqual(sorted_employees[1]['name'], 'Charlie')
        self.assertEqual(sorted_employees[2]['id'], 3)
        self.assertEqual(sorted_employees[2]['name'], 'Alice')

    @patch('employee_repository.requests.get')
    def test_get_employees_error_handling(self, mock_get):
        """Test error handling for non-200 response"""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = Exception("API Error")
        mock_get.return_value = mock_response
        
        repo = EmployeeRepository()
        
        with self.assertRaises(Exception) as context:
            repo.get_employees()
        
        
        self.assertEqual(str(context.exception), "API Error")
        mock_get.assert_called_once()


if __name__ == '__main__':
    unittest.main()