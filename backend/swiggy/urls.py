from django.urls import path

from .views import (
    oauth_callback,
    search_restaurants_view,
)


urlpatterns = [

    path(
        "oauth/callback/",
        oauth_callback,
        name="oauth_callback",
    ),

    path(
        "restaurants/",
        search_restaurants_view,
        name="search_restaurants",
    ),

]