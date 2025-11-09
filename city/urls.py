from django.urls import path ,re_path
from . import views

urlpatterns = [
    path("", views.home, name = "home"),
    re_path(r"^news/.*$", views.news, name = "news"),
    re_path(r"^management/.*$", views.management, name = "management"),
    re_path(r"^facts/.*$", views.facts, name = "facts"),
    re_path(r"^contacts/.*$", views.contacts, name = "contacts"),
    path("history/", views.history, name = "history"),
    path("history/human", views.history_human, name = "history"),
    path("history/photo", views.history_photo, name = "history"),
]







