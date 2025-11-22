from django.contrib import admin
from .models import Genre, Movie

# Register your models here.


class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


class MovieAdmin(admin.ModelAdmin):
    # fields = ('title', 'genre') #fields to be included in the admin panel
    exclude = ('date_created',)
    list_display = ('title', 'number_in_stock', 'daily_rate')


    # instead we can also specify the fields to exclude. Note the necessary final comma
# to display a second column in the admin panel, e.g., the Genre Id, we create
# the GenreAdmin class and define a tuple named list_display
admin.site.register(Genre, GenreAdmin)
admin.site.register(Movie, MovieAdmin)
