"""
this is my first python web development project
"""
from django.urls import path
from . import views
# movies/   these are possible paths
# movies/1/
app_name = 'movies'
urlpatterns = [
    # empty path represent the root of this app
    # this url pattern works in conjunction with urls.py
    path('', views.index, name='index'),
    path('<int:movie_id>', views.detail, name='details')
    # we use the int prefix here to prevent the url from accepting alpha caracters
]
