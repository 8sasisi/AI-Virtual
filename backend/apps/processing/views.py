import io
import threading

from PIL import Image, ImageColor
from django.core.files.base import ContentFile
from rest_framework import parsers, status
from rest_framework.decorators import api_view, parser_classes
from rest_framework.response import Response

from apps.uploads.models import ModelImage, ClothingImage
from .models import GenerationTask
from .serializers import GenerationTaskSerializer, GenerationTaskStatusSerializer


@api_view(["POST"])
@parser_classes([parsers.MultiPartParser, parsers.FormParser])
def start_generation(request):
    serializer = GenerationTaskSerializer(data=request.data)
    if serializer.is_valid():
        task = serializer.save()

        if not task.model_image and request.data.get("model_image_id"):
            try:
                mi = ModelImage.objects.get(id=request.data["model_image_id"])
                task.model_image.save(mi.image.name, mi.image, save=False)
            except ModelImage.DoesNotExist:
                pass

        if not task.clothing_image and request.data.get("clothing_image_id"):
            try:
                ci = ClothingImage.objects.get(id=request.data["clothing_image_id"])
                task.clothing_image.save(ci.image.name, ci.image, save=False)
            except ClothingImage.DoesNotExist:
                pass

        task.status = "processing"
        task.progress = 10
        task.save(update_fields=["status", "progress", "model_image", "clothing_image"])

        thread = threading.Thread(target=_run_processing, args=(task.id,), daemon=True)
        thread.start()

        return Response(GenerationTaskSerializer(task).data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def get_task_status(request, task_id):
    try:
        task = GenerationTask.objects.get(id=task_id)
    except GenerationTask.DoesNotExist:
        return Response({"detail": "Task not found"}, status=status.HTTP_404_NOT_FOUND)

    return Response(GenerationTaskStatusSerializer(task).data)


def _run_processing(task_id):
    from django.db import connection
    connection.close()

    try:
        task = GenerationTask.objects.get(id=task_id)
        process_images(task)
    except GenerationTask.DoesNotExist:
        pass
    except Exception as e:
        try:
            task = GenerationTask.objects.get(id=task_id)
            task.status = "failed"
            task.error_message = str(e)
            task.save(update_fields=["status", "error_message"])
        except GenerationTask.DoesNotExist:
            pass
        import traceback
        traceback.print_exc()


def process_images(task):
    model_img = Image.open(task.model_image.path).convert("RGBA")
    clothing_img = Image.open(task.clothing_image.path).convert("RGBA")

    task.progress = 30
    task.save(update_fields=["progress"])

    model_w, model_h = model_img.size
    clothing_resized = clothing_img.resize((model_w, model_h), Image.LANCZOS)

    task.progress = 50
    task.save(update_fields=["progress"])

    if task.color_hex:
        r, g, b = ImageColor.getcolor(task.color_hex, "RGB")
        overlay = Image.new("RGBA", clothing_resized.size, (r, g, b, 120))
        clothing_resized = Image.alpha_composite(clothing_resized, overlay)

    task.progress = 70
    task.save(update_fields=["progress"])

    result = Image.alpha_composite(model_img, clothing_resized)

    task.progress = 90
    task.save(update_fields=["progress"])

    buffer = io.BytesIO()
    result.convert("RGB").save(buffer, format="PNG")
    task.result_image.save(
        f"result_{task.id}.png", ContentFile(buffer.getvalue()), save=False
    )

    task.progress = 100
    task.status = "completed"
    task.save(update_fields=["progress", "status", "result_image"])
