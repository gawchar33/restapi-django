from django.urls import path
from .views import AuctionListCreateAPIView, AuctionDetailAPIView

urlpatterns = [
    path('', AuctionListCreateAPIView.as_view()),
    path('<int:pk>/', AuctionDetailAPIView.as_view()),
]
