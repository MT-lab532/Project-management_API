from rest_framework import serializer

from client.models import Client


class clientSerializer(serializer.ModelsSerializer):
    class Meta:
        model = Client
        fields = '__all__'