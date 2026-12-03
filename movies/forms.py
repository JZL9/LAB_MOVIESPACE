from django import forms
from .models import Movie


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = [
            "title",
            "description",
            "release_year",
            "category",
            "age_rating",
            "cast",
            "featured_image",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "e.g. Inception"}),
            "description": forms.Textarea(attrs={"rows": 4, "placeholder": "A short summary of the movie..."}),
            "release_year": forms.NumberInput(attrs={"placeholder": "e.g. 2010"}),
            "cast": forms.CheckboxSelectMultiple,
        }