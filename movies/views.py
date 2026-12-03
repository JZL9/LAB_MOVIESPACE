from django.shortcuts import render, redirect
from django.http import HttpRequest
from .models import Movie
from .forms import MovieForm


def all_movies_view(request: HttpRequest):
    movies = Movie.objects.order_by("-release_year")
    return render(request, "movies/all_movies.html", {"movies": movies})


def add_movie_view(request: HttpRequest):
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("movies:all_movies_view")
    else:
        form = MovieForm()

    return render(request, "movies/movie_form.html", {
        "form": form,
        "page_title": "Add Movie",
    })