import pytest
from django.urls import reverse

from events.models import Category, Event


@pytest.fixture
def event(db):
    category = Category.objects.create(name='Sport')
    return Event.objects.create(
        title='Pytest tadbir',
        date='2026-12-31',
        location='Toshkent',
        category=category,
    )


@pytest.mark.django_db
def test_event_list_view_returns_200(client, event):
    response = client.get(reverse('event_list'))

    assert response.status_code == 200
    assert event.title in response.content.decode()


@pytest.mark.django_db
def test_event_detail_view_returns_200(client, event):
    response = client.get(reverse('event_detail', args=[event.id]))

    assert response.status_code == 200
    assert event.title in response.content.decode()


@pytest.mark.django_db
def test_category_detail_view_returns_200(client, event):
    response = client.get(
        reverse('category_detail', args=[event.category.id])
    )

    assert response.status_code == 200
    assert event.title in response.content.decode()
