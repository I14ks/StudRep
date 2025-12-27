from drf_spectacular.utils import extend_schema
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from app.api.account.serializer_account.serializer_authentification import SingUpSerializer, SignInSerializer, \
    ConfirmationCodeSerializer, SendingCodeSerializer, PasswordRecoverySerializer, SignInSerializerResponse
from app.model.models_account import Teacher
from app.serializer import SerializerResponseContext, SerializerResponse, SerializerResponseContextError, Serializer400, \
    Serializer404
from functions.fun_account import send_confirmation_code
from app.models import Client


@extend_schema(
    request=SingUpSerializer,
    responses={
        201: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class SignUpViewClients(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = SingUpSerializer(data=request.data)
        if serializer.is_valid():
            try:
                client = Client.objects.create(**serializer.validated_data)
                client.set_password(serializer.validated_data["password"])  # Хешируем пароль
                client.email_confirmation_code = send_confirmation_code(serializer.validated_data["email"])
                client.set_password(serializer.validated_data["password"])
                client.save()
                return Response(SerializerResponseContext, status=status.HTTP_201_CREATED)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=SignInSerializer,
    responses={
        200: SignInSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
    # description="Пример API для обработки данных",
)
class SignInViewClients(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = SignInSerializer(data=request.data)
        if serializer.is_valid():
            try:
                email = serializer.validated_data['email']
                password = serializer.validated_data['password']
                client = Client.objects.get(email=email)
                if client.check_password(password):
                    refresh = RefreshToken.for_user(client)  # Создание Refesh и Access

                    refresh.payload.update({  # Полезная информация в самом токене

                        'user_id': client.id,

                        'first_name': client.first_name,

                        'last_name': client.last_name,
                    })
                    context = SerializerResponseContext.copy()
                    context["data"] = {"token": {

                        'refresh': str(refresh),

                        'access': str(refresh.access_token),

                    }}
                    return Response(context, status=status.HTTP_200_OK)
                else:
                    context = SerializerResponseContextError.copy()
                    context.update({"errorText": "Wrong password"})
                    return Response(context, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=ConfirmationCodeSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class ConfirmationEmailCode(APIView):
    #permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ConfirmationCodeSerializer(data=request.data)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email'])
                if str(client.email_confirmation_code) == serializer.validated_data['code']:# вот тут другие флаги
                    # client.password_recovery_confirmation = True # почему ту восстановение пароля?
                    client.email_confirmation = True
                    client.save()
                    return Response(SerializerResponseContext, status=status.HTTP_200_OK)

                context = SerializerResponseContextError.copy()
                context.update({"errorText": "Wrong code"})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)

@extend_schema(
    request=ConfirmationCodeSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class ConfirmationPasswordRecoveryCode(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ConfirmationCodeSerializer(data=request.data)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email'])
                if str(client.password_recovery_confirmation_code) == serializer.validated_data['code']:
                    client.password_recovery_confirmation = True
                    client.save()
                    return Response(SerializerResponseContext, status=status.HTTP_200_OK)

                context = SerializerResponseContextError.copy()
                context.update({"errorText": "Wrong code"})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=PasswordRecoverySerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class PasswordRecovery(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = PasswordRecoverySerializer(data=request.data)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email'])
                if client.password_recovery_confirmation:
                    if serializer.validated_data['password'] == serializer.validated_data['password_confirmation']:
                        client.set_password(serializer.validated_data['password'])
                        client.password_recovery_confirmation = False
                        client.save()
                        return Response(SerializerResponseContext, status=status.HTTP_200_OK)

                    context = SerializerResponseContextError.copy()
                    context.update({"errorText": "Passwords don't match"})
                    return Response(context, status=status.HTTP_400_BAD_REQUEST)

                context = SerializerResponseContextError.copy()
                context.update({"errorText": "The password recovery code has not been created"})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=SendingCodeSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class SendingEmailConfirmationCode(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = SendingCodeSerializer(data=request.data)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email'])
                if client is not None:
                    client.email_confirmation_code = send_confirmation_code(client.email)
                    client.save()
                    return Response(SerializerResponseContext, status=status.HTTP_200_OK)
                context = SerializerResponseContextError.copy()
                context.update({"errorText": "The user was not found"})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=SendingCodeSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class SendingPasswordRecoveryConfirmationCode(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = SendingCodeSerializer(data=request.data)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email'])
                if client is not None:
                    client.password_recovery_confirmation_code = send_confirmation_code(client.email)
                    client.save()
                    return Response(SerializerResponseContext, status=status.HTTP_200_OK)
                context = SerializerResponseContextError.copy()
                context.update({"errorText": "The user was not found"})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)

@extend_schema(
    request=SingUpSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class ClientUpdateAllParameters(APIView):
    # permission_classes = [IsAuthenticated]

    def put(self, request):
        serializer = SingUpSerializer(data=request.data)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email_client'])
                client.save(**serializer.validated_data)
                return Response(SerializerResponseContext, status=status.HTTP_201_CREATED)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)