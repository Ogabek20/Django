import pytest
from django.contrib.staticfiles import finders
from django.urls import reverse


@pytest.mark.django_db
def test_about_page_shows_static_assets(client):
    response = client.get(reverse('about'))
    html = response.content.decode()

    assert response.status_code == 200
    assert 'images/jdu-logo.svg' in html
    assert 'images/profile.jpg' in html
    assert 'video/intro.mp4' in html


def test_static_files_exist():
    for path in [
        'css/style.css',
        'images/banner.jpg',
        'images/jdu-logo.svg',
        'images/profile.jpg',
        'images/video-poster.jpg',
        'video/intro.mp4',
    ]:
        assert finders.find(path) is not None, f'{path} topilmadi'


@pytest.mark.django_db
def test_home_page_links_static_css(client):
    response = client.get(reverse('event_list'))

    assert response.status_code == 200
    assert 'css/style.css' in response.content.decode()
