"""
first web development project
"""
from django.utils import timezone
# MODELS
from django.db import models

# Create your models here.


class Genre(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

    # the above is to display the name of the Genre in the admin panel
    # instead of Genre object(1) which is the default representation


class Movie(models.Model):
    title = models.CharField(max_length=255)
    release_year = models.IntegerField()
    daily_rate = models.FloatField()
    number_in_stock = models.IntegerField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    date_created = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title
# MIGRATIONS
# when we run a migration it synchronizes our db with our model classes
# python manage.py make migrations
# this will run the migrations and update if necessary
# now, before this command can run the make migration command
# we need to register the models in the settings.py file like
# movies.apps.MoviesConfig then it will create the tables if they don't already exist
# now, the tables are not created in the db yet, they are just included in the migration
# file which is 0001_initial.py in the migration folder
# python manage.py run migrate
# to manage our sqlite database we download and run db browser for sqllite
# after making a change to a model we need to go through the same process
# making and running the migration.
# note that for the timezone.now we don't pass the now() function but just the
# reference. If we pass the function the migration will hard code the current time
# and we want this to be calculated every time this field is inserted.
# do not ever, ever, delete a migration since we'll have all sort of problems
# the migrations keep a sequence of changes on the db
# to see the sql statement of a particular migration we use
# python manage.py sqlmigrate movies 001

# ADMIN PANEL
# Django has a powerful built in administration panel
# open the terminal browser and head over to localhost:8080/admin
# since we don't have any users the first thing is to create a superuser
# python manage.py createsuperuser
# by default the admin panel manages the users but we can add other models to this panel
# in the admin.py
# from .models import Genre, Movie
# admin.site.register(Genre)
# admin.site.register(Movie)

# CUSTOMIZING ADMIN PANEL

# DATABASE ABSTRACION API
# these are functions derived from the model class for saving, deleting, etc. records

# URL PARAMETERS
