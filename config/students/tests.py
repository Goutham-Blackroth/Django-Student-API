
from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient
from unittest.mock import patch
import requests


class StudentAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='test_student',
            password='TestPassword123!'
        )

        self.client = APIClient()

    def test_student_list_requires_authentication(self):
        response = self.client.get('/api/students/')

        self.assertEqual(response.status_code, 401)

    def test_authenticated_user_can_list_students(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get('/api/students/')

        self.assertEqual(response.status_code, 200)
        
    
    def test_regular_user_cannot_create_student(self):
        self.client.force_authenticate(user=self.user)

        student_data = {
            'name': 'Test Student',
            'email': 'test_student_api@example.com',
            'age': 22,
            'course': 'Python Full Stack'
        }

        response = self.client.post(
            '/api/students/',
            student_data,
            format='json'
        )

        self.assertEqual(response.status_code, 403)


    def test_admin_can_create_student(self):
        self.user.is_staff = True
        self.user.save()

        self.client.force_authenticate(user=self.user)

        student_data = {
            'name': 'Admin Test Student',
            'email': 'admin_test_student@example.com',
            'age': 22,
            'course': 'Python Full Stack'
        }

        response = self.client.post(
            '/api/students/',
            student_data,
            format='json'
        )

        self.assertEqual(response.status_code, 201)

    def test_regular_user_cannot_access_admin_only_endpoint(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get('/api/admin-only/')

        self.assertEqual(response.status_code, 403)


    def test_admin_can_access_admin_only_endpoint(self):
        self.user.is_staff = True
        self.user.save()

        self.client.force_authenticate(user=self.user)

        response = self.client.get('/api/admin-only/')

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.data['message'],
            'Welcome Admin! You have access to this endpoint.'
        )

    
    def test_jwt_login_with_valid_credentials(self):
        login_data = {
            'username': 'test_student',
            'password': 'TestPassword123!'
        }

        response = self.client.post(
            '/api/token/',
            login_data,
            format='json'
        )

        self.assertEqual(response.status_code, 200)

        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_jwt_access_token_can_access_student_list(self):
        login_data = {
            'username': 'test_student',
            'password': 'TestPassword123!'
        }

        login_response = self.client.post(
            '/api/token/',
            login_data,
            format='json'
        )

        access_token = login_response.data['access']

        self.client.credentials(
            HTTP_AUTHORIZATION=f'Bearer {access_token}'
        )

        response = self.client.get('/api/students/')

        self.assertEqual(response.status_code, 200)
        
    def test_jwt_login_with_invalid_credentials(self):
        login_data = {
            'username': 'test_student',
            'password': 'WrongPassword123!'
        }

        response = self.client.post(
            '/api/token/',
            login_data,
            format='json'
        )

        self.assertEqual(response.status_code, 401)
        
    def test_admin_cannot_create_student_under_18(self):
        self.user.is_staff = True
        self.user.save()

        self.client.force_authenticate(user=self.user)

        student_data = {
            'name': 'Underage Student',
            'email': 'underage_test@example.com',
            'age': 17,
            'course': 'Python Full Stack'
        }

        response = self.client.post(
            '/api/students/',
            student_data,
            format='json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn('age', response.data)
        
    def test_admin_cannot_create_student_with_duplicate_email(self):
        self.user.is_staff = True
        self.user.save()

        self.client.force_authenticate(user=self.user)

        student_data = {
            'name': 'First Student',
            'email': 'duplicate_test@example.com',
            'age': 22,
            'course': 'Python Full Stack'
        }

        first_response = self.client.post(
            '/api/students/',
            student_data,
            format='json'
        )

        self.assertEqual(first_response.status_code, 201)

        duplicate_response = self.client.post(
            '/api/students/',
            student_data,
            format='json'
        )

        self.assertEqual(duplicate_response.status_code, 400)
        self.assertIn('email', duplicate_response.data)
    
    def test_regular_user_cannot_update_student(self):
        from students.models import Student

        student = Student.objects.create(
            name='Update Test Student',
            email='update_test@example.com',
            age=22,
            course='Python Full Stack'
        )

        self.client.force_authenticate(user=self.user)

        updated_data = {
            'name': 'Updated Student',
            'email': 'update_test@example.com',
            'age': 22,
            'course': 'Django'
        }

        response = self.client.put(
            f'/api/students/{student.id}/',
            updated_data,
            format='json'
        )

        self.assertEqual(response.status_code, 403)
        
    def test_regular_user_cannot_delete_student(self):
        from students.models import Student

        student = Student.objects.create(
            name='Delete Test Student',
            email='delete_test@example.com',
            age=22,
            course='Python Full Stack'
        )

        self.client.force_authenticate(user=self.user)

        response = self.client.delete(
            f'/api/students/{student.id}/'
        )

        self.assertEqual(response.status_code, 403)
        
    def test_admin_can_delete_student(self):
        from students.models import Student

        student = Student.objects.create(
            name='Admin Delete Test',
            email='admin_delete_test@example.com',
            age=22,
            course='Python Full Stack'
        )

        self.user.is_staff = True
        self.user.save()

        self.client.force_authenticate(user=self.user)

        response = self.client.delete(
            f'/api/students/{student.id}/'
        )

        self.assertEqual(response.status_code, 204)

        self.assertFalse(
            Student.objects.filter(id=student.id).exists()
        )


class ExternalPostsAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='external_api_test',
            password='TestPassword123!'
        )

        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_external_posts_requires_authentication(self):
        self.client.force_authenticate(user=None)

        response = self.client.get('/api/external-posts/')

        self.assertEqual(response.status_code, 401)

    @patch('students.views.get_external_posts')
    def test_authenticated_user_can_get_external_posts(
        self,
        mock_get_external_posts
    ):
        mock_get_external_posts.return_value = [
            {
                'userId': 2,
                'id': 11,
                'title': 'Test Post',
                'body': 'This is a test post.'
            }
        ]

        response = self.client.get(
            '/api/external-posts/?userId=2'
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(response.data[0]['userId'], 2)

        mock_get_external_posts.assert_called_once_with(
            user_id=2
        )

    def test_external_posts_rejects_invalid_user_id(self):
        response = self.client.get(
            '/api/external-posts/?userId=abc'
        )

        self.assertEqual(response.status_code, 400)

        self.assertEqual(
            response.data['error'],
            'userId must be a valid integer.'
        )

    def test_external_posts_rejects_zero_user_id(self):
        response = self.client.get(
            '/api/external-posts/?userId=0'
        )

        self.assertEqual(response.status_code, 400)

    def test_external_posts_rejects_negative_user_id(self):
        response = self.client.get(
            '/api/external-posts/?userId=-1'
        )

        self.assertEqual(response.status_code, 400)
    @patch('students.views.get_external_posts')
    def test_external_api_failure_returns_503(
        self,
        mock_get_external_posts
    ):
        mock_get_external_posts.side_effect = Exception(
            "External API unavailable"
        )

        response = self.client.get(
            '/api/external-posts/?userId=1'
        )

        self.assertEqual(response.status_code, 503)

        self.assertEqual(
            response.data['error'],
            'External service is temporarily unavailable.'
        )

    @patch(
        'services.external_api.requests.get',
        side_effect=requests.exceptions.Timeout
    )
    def test_external_api_timeout_returns_503(self, mock_get):
        response = self.client.get(
            '/api/external-posts/?userId=1'
        )

        self.assertEqual(response.status_code, 503)

        self.assertEqual(
            response.data['error'],
            'External service is temporarily unavailable.'
        )