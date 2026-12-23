from django.views.generic import DetailView, ListView

from .models import Ticket


class TicketListView(ListView):
    model = Ticket
    context_object_name = "tickets"
    ordering = ["-created_at"]  # newest first


class TicketDetailView(DetailView):
    model = Ticket