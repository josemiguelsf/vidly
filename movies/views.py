"""
my first python web development project
"""
from django.http import HttpResponse, Http404
from django.shortcuts import render, get_object_or_404
from .models import Movie
# Create your views here.


def index(request):
    # '''returns a simple greeting'''
    movies = Movie.objects.all()
    # SELECT * FROM
    # movie.objects.filter("release_year = 1988")
    # movie.objects.get(id=1)
    # all these and more are database abstraction
    # if any of these apis doesn't serve our purpose we can always send raw sql statement
    # list comprehension to get all titles [m.title for m in movies]
    # to get the list separated by commas
    # output = ', '.join([m.title for m in movies])
    # to a view we don't want to pass a string
    # return HttpResponse("hello world jose")
    # return HttpResponse(output)
    return render(request, "movies/index.html", {'movies': movies})


def detail(request, movie_id):
    # return HttpResponse(movie_id)
    # try:
    #   movie = Movie.objects.get(id=movie_id)
    #  return render(request, 'movies/details.html', {'movie': movie})
    # except Movie.DoesNotExist:
    #   raise Http404()
    # instead of using this try-catch block django has a simpler approach as follows
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, 'movies/details.html', {'movie': movie})
