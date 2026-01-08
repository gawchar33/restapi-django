from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Auction
from .serializers import AuctionSerializer

class AuctionListCreateAPIView(APIView):

    def get(self, request):
        auctions = Auction.objects.all()
        serializer = AuctionSerializer(auctions, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AuctionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AuctionDetailAPIView(APIView):

    def get(self, request, pk):
        try:
            auction = Auction.objects.get(pk=pk)
        except Auction.DoesNotExist:
            return Response({"error": "Auction not found"}, status=404)

        serializer = AuctionSerializer(auction)
        return Response(serializer.data)

    def put(self, request, pk):
        try:
            auction = Auction.objects.get(pk=pk)
        except Auction.DoesNotExist:
            return Response({"error": "Auction not found"}, status=404)

        serializer = AuctionSerializer(auction, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        try:
            auction = Auction.objects.get(pk=pk)
        except Auction.DoesNotExist:
            return Response({"error": "Auction not found"}, status=404)

        auction.delete()
        return Response({"message": "Auction deleted"})

