from rest_framework import serializers
from accounts.models import User
from logbook.models import LogEntry


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ["id", "email", "username", "role"]



class LogSerializer(serializers.ModelSerializer):

    class Meta:
        model = LogEntry
        fields = ["id", "email", "username", "role"]