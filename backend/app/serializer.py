import coreschema
from rest_framework import serializers
from rest_framework.fields import DictField, ListField
from rest_framework.schemas import coreapi



class Serializer404(serializers.Serializer):
    data = serializers.CharField(
        default='null', allow_blank=True, allow_null=True)
    error = serializers.BooleanField(default=True)
    errorText = DictField(child=ListField(child=serializers.CharField(default='Текст ошибки')))
    additionalErrors = serializers.DictField(default='{}')


class Serializer400(serializers.Serializer):
    data = serializers.CharField(
        default='null', allow_blank=True, allow_null=True)
    error = serializers.BooleanField(default=True)
    errorText = DictField(child=ListField(child=serializers.CharField(default='Текст ошибки')))
    additionalErrors = serializers.DictField(default='{}')


class SerializerResponse(serializers.Serializer):
    data = serializers.CharField(
        default='null', allow_blank=True, allow_null=True)
    error = serializers.BooleanField(default=False)
    errorText = serializers.DictField(child=serializers.CharField(default='Текст ошибки'))
    additionalErrors = serializers.DictField(default='{}')


SerializerResponseContext = {
    'data': None,
    'error': False,
    'errorText': None,
    "additionalErrors": {}
}

SerializerResponseContextError = {
    'data': None,
    'error': True,
    'errorText': {"global": ['Data validity error']},
    "additionalErrors": {}
}
