from django.shortcuts import render
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    UserPassesTestMixin
)

from .models import Entry


class EntryListView(LoginRequiredMixin, ListView):

    model = Entry

    template_name = 'journal/home.html'

    context_object_name = 'entries'

    ordering = ['-date_creation']

    paginate_by = 5


class EntryDetailView(LoginRequiredMixin, DetailView):

    model = Entry

    template_name = 'journal/detail.html'


class EntryCreateView(LoginRequiredMixin, CreateView):

    model = Entry

    fields = ['categorie', 'titre', 'contenu', 'image']

    template_name = 'journal/create.html'

    success_url = reverse_lazy('home')

    def form_valid(self, form):

        form.instance.auteur = self.request.user

        return super().form_valid(form)


class EntryUpdateView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    UpdateView
):

    model = Entry

    fields = ['categorie', 'titre', 'contenu', 'image']

    template_name = 'journal/update.html'

    success_url = reverse_lazy('home')

    def test_func(self):

        entry = self.get_object()

        return self.request.user == entry.auteur


class EntryDeleteView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    DeleteView
):

    model = Entry

    template_name = 'journal/delete.html'

    success_url = reverse_lazy('home')

    def test_func(self):

        entry = self.get_object()

        return self.request.user == entry.auteur
# Create your views here.
