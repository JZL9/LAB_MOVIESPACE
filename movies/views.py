from django.shortcuts import render, redirect, get_object_or_404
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

def movie_detail_view(request: HttpRequest, movie_id: int):
    movie = get_object_or_404(Movie, pk=movie_id)
    cast = movie.cast.order_by("name")
    return render(request, "movies/movie_detail.html", {"movie": movie, "cast": cast})


def update_movie_view(request: HttpRequest, movie_id: int):
    movie = get_object_or_404(Movie, pk=movie_id)

    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            return redirect("movies:movie_detail_view", movie_id=movie.id)
    else:
        form = MovieForm(instance=movie)

    return render(request, "movies/movie_form.html", {
        "form": form,
        "movie": movie,
        "page_title": f"Edit {movie.title}",
    })


def delete_movie_view(request: HttpRequest, movie_id: int):
    movie = get_object_or_404(Movie, pk=movie_id)

    if request.method == "POST":
        movie.delete()
        return redirect("movies:all_movies_view")

    return render(request, "movies/movie_confirm_delete.html", {"movie": movie})