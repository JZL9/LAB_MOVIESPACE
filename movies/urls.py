from django.urls import path
from . import views

app_name = "movies"

urlpatterns = [
    path("", views.all_movies_view, name="all_movies_view"),
    path("new/", views.add_movie_view, name="add_movie_view"),
]