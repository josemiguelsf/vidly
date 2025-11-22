from django.db import models
from tastypie.resources import ModelResource
from movies.models import Movie


class MovieResource(ModelResource):
    class Meta:
        queryset = Movie.objects.all()
        resource_name = 'movies'  # this means that later we'll have an api like api/movies
# the queryset returns a query that will be executed later. This is what is called lazy loading
        # in case we want to exclude certain fields from the api
        excludes = ['date_created']
# Create your models here.
