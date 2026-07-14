from rest_framework import parsers, status
from rest_framework.decorators import api_view, parser_classes
from rest_framework.response import Response

from .serializers import ClothingImageSerializer, ModelImageSerializer


@api_view(["POST"])
@parser_classes([parsers.MultiPartParser, parsers.FormParser])
def upload_model(request):
    serializer = ModelImageSerializer(data=request.data)
    if serializer.is_valid():
        if request.user.is_authenticated:
            serializer.save(user=request.user)
        else:
            serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["POST"])
@parser_classes([parsers.MultiPartParser, parsers.FormParser])
def upload_clothing(request):
    serializer = ClothingImageSerializer(data=request.data)
    if serializer.is_valid():
        if request.user.is_authenticated:
            serializer.save(user=request.user)
        else:
            serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
