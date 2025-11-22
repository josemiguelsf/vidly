"""
URL configuration for vidly project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from api.models import MovieResource
from . import views

movie_resource = MovieResource()
urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('movies/', include('movies.urls', namespace='movies')),
    # this tells django that all urls starting with movies
    # should be converted through the movies.url file included
    path('api/', include(movie_resource.urls))
]


# CREATING APIs
# exposing endpoints that begin with apis, e.g., https://localhost:8080/api/movies
# one library to build apis is django-tastypie so we do pipenv install django-tastypie
# remember that each installed app has to be registered in the settings.py file
