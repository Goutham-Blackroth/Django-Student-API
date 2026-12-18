
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .serializers import UserRegistrationSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser

class UserRegistrationView(generics.CreateAPIView):
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]
    
class AdminOnlyView(APIView):

    permission_classes = [IsAdminUser]

    def get(self, request):
        return Response({
            "message": "Welcome Admin! You have access to this endpoint."
        })
