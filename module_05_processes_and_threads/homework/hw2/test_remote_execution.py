import unittest
from module_05_processes_and_threads.homework.hw2.remote_execution import app

class RunCodeTests(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.client = app.test_client()

    def test_successful_code(self):
        # Test normal python code execution
        response = self.client.post('/run_code', data={
            'code': "print('hello from test')",
            'timeout': 5
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn("hello from test", response.get_data(as_text=True))
        self.assertIn("stderr: ", response.get_data(as_text=True))
        self.assertIn("process was killed by timeout: False", response.get_data(as_text=True))

    def test_code_timeout(self):
        # Test code that will timeout (sleep longer than timeout)
        response = self.client.post('/run_code', data={
            'code': "import time; time.sleep(10)",
            'timeout': 1
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn("process was killed by timeout: True", response.get_data(as_text=True))

    def test_missing_code(self):
        # Test request with missing code field (validation error)
        response = self.client.post('/run_code', data={
            'timeout': 5
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn("Bad request. Error =", response.get_data(as_text=True))

    def test_invalid_timeout(self):
        # Test invalid timeout type (string instead of integer)
        response = self.client.post('/run_code', data={
            'code': "print('test')",
            'timeout': "notanumber"
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn("Bad request. Error =", response.get_data(as_text=True))

if __name__ == '__main__':
    unittest.main()
