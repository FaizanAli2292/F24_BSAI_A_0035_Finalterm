from django.contrib import admin

from .models import Category, Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("title", "priority", "category", "reporter", "created_at")


admin.site.register(Category)