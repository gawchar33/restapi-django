from django.urls import path
from .views import PlanListCreateAPIView

urlpatterns = [
    path("", PlanListCreateAPIView.as_view()),
]
