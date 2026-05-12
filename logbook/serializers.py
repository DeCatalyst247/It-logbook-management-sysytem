from rest_framework import serializers
from logbook.models import Log


class LogSerializer(serializers.ModelSerializer):

    student = serializers.StringRelatedField()

    class Meta:
        model = Log
        fields = "__all__"