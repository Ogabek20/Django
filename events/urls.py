from django.contrib.auth import views as auth_views
from django.urls import path, include

from . import views
from .forms import LoginForm

urlpatterns = [
    # Asosiy sahifa + FBV - barcha tadbirlar
    path('', views.event_list, name='event_list'),
    path('events/', views.event_list, name='event_list'),

    # CBV - barcha tadbirlar
    path('events-cbv/', views.EventListView.as_view(), name='event_list_cbv'),

    # Forma (yangi tadbir qo'shish)
    path('events/new/', views.event_create, name='event_create'),

    # Bitta tadbir - dinamik URL
    path('events/<int:id>/', views.event_detail, name='event_detail'),
    path('events/<int:id>/edit/', views.event_edit, name='event_edit'),
    path('events/<int:id>/delete/', views.event_delete, name='event_delete'),
    path('events/<int:id>/register/', views.event_register, name='event_register'),
    path('events/<int:id>/unregister/', views.event_unregister, name='event_unregister'),

    # Kategoriyalar
    path('categories/', views.category_list, name='category_list'),
    path('categories/<int:id>/', views.category_detail, name='category_detail'),

    # Universitet / loyiha haqida
    path('about/', views.about, name='about'),

    # Autentifikatsiya
    path('accounts/register/', views.register, name='register'),
    path(
        'accounts/login/',
        auth_views.LoginView.as_view(authentication_form=LoginForm),
        name='login',
    ),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('accounts/', include('django.contrib.auth.urls')),
]
# int (sonlar), str (matn, slayshdan tashqari), slug (harflar-sonlar-defis),
