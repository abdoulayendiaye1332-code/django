from django.urls import path

from .views import (
    EntryListView,
    EntryDetailView,
    EntryCreateView,
    EntryUpdateView,
    EntryDeleteView
)

urlpatterns = [

    path('', EntryListView.as_view(), name='home'),

    path('entry/<int:pk>/', EntryDetailView.as_view(), name='detail'),

    path('create/', EntryCreateView.as_view(), name='create'),

    path('update/<int:pk>/', EntryUpdateView.as_view(), name='update'),

    path('delete/<int:pk>/', EntryDeleteView.as_view(), name='delete'),
]