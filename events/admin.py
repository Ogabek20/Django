from django.contrib import admin

from .models import Category, Event, Registration


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'events_count')
    search_fields = ('name',)

    @admin.display(description='Tadbirlar soni')
    def events_count(self, obj):
        return obj.events.count()


class RegistrationInline(admin.TabularInline):
    model = Registration
    extra = 0
    readonly_fields = ('created_at',)
    autocomplete_fields = ('user',)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'location', 'category', 'registration_count')
    list_filter = ('category', 'date')
    search_fields = ('title', 'location')
    list_select_related = ('category',)
    date_hierarchy = 'date'
    inlines = [RegistrationInline]

    @admin.display(description='Ro‘yxatdan o‘tganlar')
    def registration_count(self, obj):
        return obj.registrations.count()


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('event', 'user', 'created_at')
    list_filter = ('event',)
    search_fields = ('user__username', 'event__title')
    autocomplete_fields = ('event', 'user')
