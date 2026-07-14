from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import GenerationHistory
from .serializers import GenerationHistorySerializer


@api_view(["GET"])
def list_history(request):
    if request.user.is_authenticated:
        history = GenerationHistory.objects.filter(user=request.user)
    else:
        history = GenerationHistory.objects.none()
    serializer = GenerationHistorySerializer(history, many=True)
    return Response(serializer.data)


@api_view(["DELETE"])
def delete_history(request, history_id):
    try:
        history = GenerationHistory.objects.get(id=history_id)
    except GenerationHistory.DoesNotExist:
        return Response({"detail": "Not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.user.is_authenticated and history.user != request.user:
        return Response({"detail": "Forbidden"}, status=status.HTTP_403_FORBIDDEN)

    history.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
