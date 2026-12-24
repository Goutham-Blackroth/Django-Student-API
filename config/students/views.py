from rest_framework import viewsets

from .models import Student
from .serializers import StudentSerializer
from .permissions import IsAdminOrReadOnly

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
import logging

from services.external_api import get_external_posts

logger = logging.getLogger(__name__)


class StudentViewSet(viewsets.ModelViewSet):

    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAdminOrReadOnly]

class ExternalPostsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user_id = request.query_params.get("userId", "1")

        # Validate userId
        try:
            user_id = int(user_id)

            if user_id <= 0:
                return Response(
                    {"error": "userId must be a positive integer."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        except ValueError:
            return Response(
                {"error": "userId must be a valid integer."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            posts = get_external_posts(user_id=user_id)
            return Response(posts, status=status.HTTP_200_OK)

        except Exception:
            logger.exception("External API request failed.")

            return Response(
                {"error": "External service is temporarily unavailable."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )