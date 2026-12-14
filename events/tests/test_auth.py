from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthTests(TestCase):
    def test_login_page_returns_200(self):
        response = self.client.get(reverse('login'))

        self.assertEqual(response.status_code, 200)

    def test_register_creates_user_and_logs_in(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'newuser',
                'email': 'newuser@example.com',
                'password1': 'VeryStrongPass123',
                'password2': 'VeryStrongPass123',
            },
        )

        self.assertRedirects(response, reverse('event_list'))
        self.assertTrue(User.objects.filter(username='newuser').exists())
        self.assertIn('_auth_user_id', self.client.session)

    def test_login_and_logout(self):
        User.objects.create_user(
            username='loginuser',
            password='StrongPass123',
        )

        response = self.client.post(
            reverse('login'),
            {'username': 'loginuser', 'password': 'StrongPass123'},
        )

        self.assertRedirects(response, reverse('event_list'))
        self.assertIn('_auth_user_id', self.client.session)

        response = self.client.post(reverse('logout'))

        self.assertRedirects(response, reverse('event_list'))
        self.assertNotIn('_auth_user_id', self.client.session)
