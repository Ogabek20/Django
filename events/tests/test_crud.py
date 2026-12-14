from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from events.models import Category, Event, Registration


class EventTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='StrongPass123',
        )
        self.category = Category.objects.create(
            name='IT',
            description='Axborot texnologiyalari tadbirlari',
        )
        self.event = Event.objects.create(
            title='Test tadbir',
            date='2026-12-31',
            location='Toshkent',
            category=self.category,
            created_by=self.user,
        )

    def test_event_list_page(self):
        response = self.client.get(reverse('event_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.event.title)

    def test_event_detail_page(self):
        response = self.client.get(
            reverse('event_detail', args=[self.event.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.event.location)
        self.assertContains(response, self.category.name)

    def test_missing_event_returns_404(self):
        response = self.client.get(reverse('event_detail', args=[999999]))

        self.assertEqual(response.status_code, 404)

    def test_event_create_requires_login(self):
        response = self.client.get(reverse('event_create'))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('event_create')}",
        )

    def test_logged_in_user_can_create_event(self):
        self.client.login(username='testuser', password='StrongPass123')

        response = self.client.post(
            reverse('event_create'),
            {
                'title': 'Yangi tadbir',
                'date': '2027-01-15',
                'location': 'Samarqand',
                'category': self.category.id,
                'description': 'Yangi tadbir tavsifi',
            },
        )

        new_event = Event.objects.get(title='Yangi tadbir')
        self.assertRedirects(
            response,
            reverse('event_detail', args=[new_event.id]),
        )
        self.assertEqual(new_event.created_by, self.user)
        self.assertEqual(new_event.category, self.category)

    def test_invalid_event_create_shows_form_errors(self):
        self.client.login(username='testuser', password='StrongPass123')

        response = self.client.post(
            reverse('event_create'),
            {'title': '', 'date': '', 'location': ''},
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)

    def test_event_edit_updates_event(self):
        self.client.login(username='testuser', password='StrongPass123')

        response = self.client.post(
            reverse('event_edit', args=[self.event.id]),
            {
                'title': 'Tahrirlangan tadbir',
                'date': '2027-02-20',
                'location': 'Buxoro',
                'category': self.category.id,
            },
        )

        self.assertRedirects(
            response,
            reverse('event_detail', args=[self.event.id]),
        )
        self.event.refresh_from_db()
        self.assertEqual(self.event.title, 'Tahrirlangan tadbir')
        self.assertEqual(self.event.location, 'Buxoro')

    def test_event_delete_removes_event(self):
        self.client.login(username='testuser', password='StrongPass123')

        response = self.client.post(
            reverse('event_delete', args=[self.event.id])
        )

        self.assertRedirects(response, reverse('event_list'))
        self.assertFalse(Event.objects.filter(id=self.event.id).exists())

    def test_user_can_register_for_event(self):
        self.client.login(username='testuser', password='StrongPass123')

        response = self.client.post(
            reverse('event_register', args=[self.event.id])
        )

        self.assertRedirects(
            response,
            reverse('event_detail', args=[self.event.id]),
        )
        self.assertTrue(
            Registration.objects.filter(
                event=self.event,
                user=self.user,
            ).exists()
        )

    def test_registration_requires_login(self):
        response = self.client.post(
            reverse('event_register', args=[self.event.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response.url)
