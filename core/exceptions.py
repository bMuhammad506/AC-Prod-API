from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    # If DRF handled it → modify response format
    if response is not None:
        return Response({
            "success": False,
            "errors": response.data,
            "status_code": response.status_code,
        }, status=response.status_code)

    # If it's NOT handled (like IntegrityError, etc.)
    return Response({
        "success": False,
        "errors": "Something went wrong",
    }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)