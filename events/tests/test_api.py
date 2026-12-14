import pytest
from django.urls import reverse

from events.models import Category, Event


@pytest.mark.django_db
def test_event_api_list(client):
    category = Category.objects.create(name='Ta’lim')
    Event.objects.create(
        title='API tadbir',
        date='2027-05-01',
        location='Toshkent',
        category=category,
    )

    response = client.get(reverse('event-list'))

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]['title'] == 'API tadbir'
    assert data[0]['category_name'] == 'Ta’lim'


@pytest.mark.django_db
def test_event_api_detail(client):
    event = Event.objects.create(
        title='API detail',
        date='2027-05-02',
        location='Samarqand',
    )

    response = client.get(reverse('event-detail', args=[event.id]))

    assert response.status_code == 200
    assert response.json()['title'] == 'API detail'
