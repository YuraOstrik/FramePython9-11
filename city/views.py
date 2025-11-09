from django.shortcuts import render
from django.urls import path

from django.http import HttpResponse

mass = ["","news/","management/","facts/","contacts"]

def home(request):
    return HttpResponse("<h1>Головна сторінка</h1> <h2><a href='/news/'>Next</a></h2>")

def news(request):
    return HttpResponse("<h1>Розділ Новини міста</h1> <h2><a href='/management/'>Next</a></h2>")

def management(request):
    return HttpResponse("<h1>Розділ Керівництво міста</h1> <h2><a href='/facts/'>Next</a></h2>")

def facts(request):
    return HttpResponse("<h1>Розділ Факти про місто</h1> <h2><a href='/contacts/'>Next</a></h2>")

def contacts(request):
    return HttpResponse("<h1>Розділ Контактні телефони</h1> <h2><a href='/'>Next</a></h2>")

def history(request):
    return HttpResponse("<h1>Розділ Історії вашого міста - Головна сторінка</h1>")

def history_human(request):
    return HttpResponse("<h1>Найвідоміші люди вашого міста</h1>")

def history_photo(request):
    return HttpResponse("<h1>Фотографії вашого міста</h1>")















