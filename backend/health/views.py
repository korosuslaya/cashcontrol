from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.db import connection


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    try:
        connection.ensure_connection()
        return Response(
            {
                'status': 'healthy',
                'message': 'Backend is running successfully',
                'database': 'connected'
            },
            status=status.HTTP_200_OK
        )
    except Exception as e:
        return Response(
            {
                'status': 'unhealthy',
                'message': str(e),
                'database': 'disconnected'
            },
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )
