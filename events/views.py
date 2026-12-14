from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.views.generic import ListView

from .forms import EventForm, RegisterForm
from .models import Category, Event, Registration


# Function-based view
def event_list(request):
    events = (
        Event.objects.select_related('category')
        .annotate(registrations_count=Count('registrations'))
    )
    categories = Category.objects.annotate(events_count=Count('events'))

    query = request.GET.get('q', '').strip()
    category_id = request.GET.get('category', '').strip()

    if query:
        events = events.filter(
            Q(title__icontains=query) | Q(location__icontains=query)
        )
    if category_id.isdigit():
        events = events.filter(category_id=category_id)

    return render(request, 'events/event_list.html', {
        'events': events,
        'categories': categories,
        'query': query,
        'selected_category': category_id,
        'total_events': Event.objects.count(),
        'total_categories': Category.objects.count(),
    })


# Class-based view
class EventListView(ListView):
    model = Event
    template_name = 'events/event_list.html'
    context_object_name = 'events'

    def get_queryset(self):
        return Event.objects.select_related('category')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.annotate(
            events_count=Count('events')
        )
        context['total_events'] = Event.objects.count()
        context['total_categories'] = Category.objects.count()
        return context


# Detail view
def event_detail(request, id):
    event = get_object_or_404(
        Event.objects.select_related('category').prefetch_related(
            'registrations__user'
        ),
        id=id,
    )
    is_registered = (
        request.user.is_authenticated
        and event.registrations.filter(user=request.user).exists()
    )

    return render(request, 'events/event_detail.html', {
        'event': event,
        'is_registered': is_registered,
    })


# Forma view - forma ko'rsatadi (GET) va ma'lumotni qabul qiladi (POST)
@login_required
def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():            # ma'lumot to'g'ri kiritildimi?
            event = form.save(commit=False)
            event.created_by = request.user
            event.save()               # bazaga saqlash
            messages.success(request, 'Yangi tadbir muvaffaqiyatli qo‘shildi!')
            return redirect('event_detail', id=event.id)
    else:
        form = EventForm()             # bo'sh forma ko'rsatish

    return render(request, 'events/event_form.html', {
        'form': form,
        'page_title': 'Yangi tadbir qo‘shish',
    })


@login_required
def event_edit(request, id):
    event = get_object_or_404(Event, id=id)

    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tadbir muvaffaqiyatli tahrirlandi!')
            return redirect('event_detail', id=event.id)
    else:
        form = EventForm(instance=event)

    return render(request, 'events/event_form.html', {
        'form': form,
        'page_title': 'Tadbirni tahrirlash',
        'event': event,
    })


@login_required
def event_delete(request, id):
    event = get_object_or_404(Event, id=id)

    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Tadbir o‘chirildi.')
        return redirect('event_list')

    return render(request, 'events/event_confirm_delete.html', {'event': event})


@login_required
@require_POST
def event_register(request, id):
    event = get_object_or_404(Event, id=id)
    _, created = Registration.objects.get_or_create(
        event=event,
        user=request.user,
    )

    if created:
        messages.success(request, 'Siz tadbirga muvaffaqiyatli ro‘yxatdan o‘tdingiz!')
    else:
        messages.info(request, 'Siz allaqachon bu tadbirga ro‘yxatdan o‘tgansiz.')

    return redirect('event_detail', id=event.id)


@login_required
@require_POST
def event_unregister(request, id):
    event = get_object_or_404(Event, id=id)
    Registration.objects.filter(event=event, user=request.user).delete()
    messages.info(request, 'Ro‘yxatdan o‘tish bekor qilindi.')

    return redirect('event_detail', id=event.id)


def category_list(request):
    categories = Category.objects.annotate(events_count=Count('events'))

    return render(request, 'events/category_list.html', {
        'categories': categories,
    })


def about(request):
    return render(request, 'events/about.html')


def category_detail(request, id):
    category = get_object_or_404(Category, id=id)
    events = category.events.select_related('category').annotate(
        registrations_count=Count('registrations')
    )

    return render(request, 'events/category_detail.html', {
        'category': category,
        'events': events,
    })


def register(request):
    if request.user.is_authenticated:
        return redirect('event_list')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request,
                f'Xush kelibsiz, {user.username}! Hisobingiz yaratildi.',
            )
            return redirect('event_list')
    else:
        form = RegisterForm()

    return render(request, 'registration/register.html', {'form': form})
