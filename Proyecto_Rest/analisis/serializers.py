
from rest_framework import serializers

class ChartRequestSerializer(serializers.Serializer):

    prompt = serializers.CharField(
        required=True,
        allow_blank=False,
        trim_whitespace=True,
        max_length=2000,
    )
