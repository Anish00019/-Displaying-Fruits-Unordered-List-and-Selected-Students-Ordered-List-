from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("", RedirectView.as_view(url="/fruits-students/")),
    path("", include("fruits_app.urls")),
]
