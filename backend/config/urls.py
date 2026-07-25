from django.contrib import admin
from django.urls import include, path


urlpatterns = [

    path(
        "admin/",
        admin.site.urls,
    ),

    path(
        "api/users/",
        include("users.urls"),
    ),

    path(
        "api/swiggy/",
        include("swiggy.urls"),
    ),
    path(
    "api/recommendations/",
    include("recommendations.urls"),
),
]