from django.urls import path

from .views import UserInteractionView


urlpatterns = [

    path(
        "interactions/",
        UserInteractionView.as_view(),
        name="interactions",
    ),

]