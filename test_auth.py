
import unittest
import json
from app import create_app
from app.extensions import db
from app.config import TestingConfig
from app.models.models import User

class AuthTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app(TestingConfig)
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_registration(self):
        response = self.client.post('/api/auth/register', data=json.dumps({
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'password123'
        }), content_type='application/json')
        self.assertEqual(response.status_code, 201)
        self.assertIn('User registered successfully', str(response.data))

    def test_login(self):
        # First register
        self.client.post('/api/auth/register', data=json.dumps({
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'password123'
        }), content_type='application/json')
        
        # Then login
        response = self.client.post('/api/auth/login', data=json.dumps({
            'username': 'testuser',
            'password': 'password123'
        }), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertIn('access_token', str(response.data))

if __name__ == '__main__':
    unittest.main()
