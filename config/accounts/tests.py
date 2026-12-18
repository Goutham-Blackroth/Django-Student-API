#from django.test import TestCase


from rest_framework.test import APITestCase


class UserRegistrationAPITest(APITestCase):

    def test_user_registration_with_invalid_email(self):
        registration_data = {
            'username': 'invalid_email_user',
            'email': 'invalid-email',
            'password': 'TestPassword123!'
        }

        response = self.client.post(
            '/api/register/',
            registration_data,
            format='json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn('email', response.data)
        
    def test_user_registration_with_valid_data(self):
        registration_data = {
            'username': 'new_test_user',
            'email': 'new_test_user@example.com',
            'password': 'TestPassword123!'
        }

        response = self.client.post(
            '/api/register/',
            registration_data,
            format='json'
        )

        self.assertEqual(response.status_code, 201)

        self.assertEqual(
            response.data['username'],
            'new_test_user'
        )
        
    def test_user_registration_with_duplicate_username(self):
        registration_data = {
            'username': 'existing_test_user',
            'email': 'existing_test_user@example.com',
            'password': 'TestPassword123!'
        }

        self.client.post(
            '/api/register/',
            registration_data,
            format='json'
        )

        duplicate_data = {
            'username': 'existing_test_user',
            'email': 'another_test_user@example.com',
            'password': 'TestPassword123!'
        }

        response = self.client.post(
            '/api/register/',
            duplicate_data,
            format='json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn('username', response.data)
        
    def test_user_registration_with_duplicate_email(self):
        registration_data = {
            'username': 'first_email_user',
            'email': 'duplicate_email@example.com',
            'password': 'TestPassword123!'
        }

        self.client.post(
            '/api/register/',
            registration_data,
            format='json'
        )

        duplicate_data = {
            'username': 'second_email_user',
            'email': 'duplicate_email@example.com',
            'password': 'TestPassword123!'
        }

        response = self.client.post(
            '/api/register/',
            duplicate_data,
            format='json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn('email', response.data)
        
    def test_user_password_is_hashed(self):
        from django.contrib.auth.models import User

        registration_data = {
            'username': 'hashed_password_user',
            'email': 'hashed_password@example.com',
            'password': 'TestPassword123!'
        }

        self.client.post(
            '/api/register/',
            registration_data,
            format='json'
        )

        user = User.objects.get(
            username='hashed_password_user'
        )

        self.assertNotEqual(
            user.password,
            'TestPassword123!'
        )

        self.assertTrue(
            user.check_password('TestPassword123!')
        )
    
    def test_user_registration_with_short_password(self):
        registration_data = {
            'username': 'short_password_user',
            'email': 'short_password@example.com',
            'password': 'Test12'
        }

        response = self.client.post(
            '/api/register/',
            registration_data,
            format='json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn('password', response.data)