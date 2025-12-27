from rest_framework import serializers

from app.serializer import SerializerResponse
from app.serializerfield import PhoneNumberField


class SingUpSerializer(serializers.Serializer):
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)
    birthdate = serializers.DateField()
    email = serializers.EmailField()
    phonenumbers = PhoneNumberField()
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirmation = serializers.CharField(write_only=True, min_length=8)

    def validate_username(self, value):
        if "@" in value:
            raise serializers.ValidationError("Username must not contain the '@' character.")
        return value

    def validate(self, data):
        if data["first_name"].lower() == "admin":
            raise serializers.ValidationError({"first_name": "Invalid user name."})

        if data["last_name"].lower() == "admin":
            raise serializers.ValidationError({"last_name": "Invalid user name."})

        if data["password"] != data["password_confirmation"]:
            raise serializers.ValidationError({"password_confirmation": "The passwords don't match."})

        # Удаляем password_confirmation перед возвратом данных
        data.pop("password_confirmation", None)
        return data


class SignInSerializerResponseFiledToken(serializers.Serializer):
    refresh = serializers.CharField()
    access = serializers.CharField()


class SignInSerializerResponseFiled(serializers.Serializer):
    token = SignInSerializerResponseFiledToken()


class SignInSerializerResponse(SerializerResponse):
    data = SignInSerializerResponseFiled()


class SignInSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)


class SerializerEmailCode(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=6, max_length=6)


class ConfirmationCodeSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=7, max_length=7)


class SendingCodeSerializer(serializers.Serializer):
    email = serializers.EmailField()


class PasswordRecoverySerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirmation = serializers.CharField(write_only=True, min_length=8)
