from django.urls import path, include
from api.views import HelloView

urlpatterns = [
    path("/", HelloView.as_view(), name="")
]
