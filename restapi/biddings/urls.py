from django.urls import path
from .views import BiddingListCreateAPIView

urlpatterns = [
    path('', BiddingListCreateAPIView.as_view()),
]
