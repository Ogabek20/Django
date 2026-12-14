import pytest

from events.models import Category, Event


@pytest.mark.django_db
def test_event_title_and_str():
    category = Category.objects.create(name='Musiqa')
    event = Event.objects.create(
        title='Pytest tadbir',
        date='2026-12-31',
        location='Toshkent',
        category=category,
    )

    assert event.title == 'Pytest tadbir'
    assert str(event) == 'Pytest tadbir'
    assert event.category == category
    assert category.events.count() == 1
    assert Event.objects.count() == 1
