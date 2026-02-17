from rest_framework.views import exception_handler
from rest_framework.response import Response


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is None:
        return Response(
            {"success": False, "error": {"message": "Unexpected error"}},
            status=500
        )

    # DRF hatalarını tek formata sok
    return Response(
        {"success": False, "error": {"details": response.data}},
        status=response.status_code
    )
