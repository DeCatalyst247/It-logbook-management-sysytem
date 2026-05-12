from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from logbook.models import LogEntry
from .serializers import LogSerializer




@api_view(["GET"])
@permission_classes([IsAuthenticated])
def current_user(request):
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def my_logs(request):

    logs = LogEntry.objects.filter(student=request.user)
    serializer = LogSerializer(logs, many=True)

    return Response(serializer.data)



@api_view(["POST"])
@permission_classes([IsAuthenticated])
def create_log_api(request):

    serializer = LogSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save(student=request.user)
        return Response(serializer.data)

    return Response(serializer.errors)