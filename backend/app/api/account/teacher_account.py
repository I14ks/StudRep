from datetime import datetime, timedelta
import calendar
from django.db.models import Count
from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from app.api.account.serializer_account.serializer_account import *
from app.api.account.serializer_account.serializer_authentification import SignInSerializer, SingUpSerializer
from app.model.models_account import Client, Teacher, Calendar, CalendarService, StudyContract, InvoiceActual, Invoice
from app.serializer import SerializerResponseContext, SerializerResponseContextError, Serializer404, Serializer400, \
    SerializerResponse
from functions.fun_db import get_teacher_schedule_future_range


@extend_schema(
    request=SingUpSerializer,
    responses={
        201: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    }
)
class SignUpViewTeacher(APIView):
    # permission_classes = [AllowAny]

    def post(self, request):
        serializer = SingUpSerializer(data=request.data)
        if serializer.is_valid():
            try:
                teacher = Teacher.objects.create(**serializer.validated_data)
                teacher.set_password(serializer.validated_data['password'])
                # teacher.email_confirmation_code = send_confirmation_code(serializer.validated_data["email"])
                teacher.save()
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
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
    # description="Пример API для обработки данных",
)
class SignInViewTeacher(APIView):
    # permission_classes = [AllowAny]

    def post(self, request):
        serializer = SignInSerializer(data=request.data)
        if serializer.is_valid():
            try:
                email = serializer.validated_data['email']
                password = serializer.validated_data['password']
                client = Client.objects.get(email=email)
                if client.check_password(password):
                    return Response(SerializerResponseContext, status=status.HTTP_200_OK)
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
    request=LinkApplicationSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class LinkStudyContractTeacher(APIView):
    # permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = LinkApplicationSerializer(data=request.data)
        if serializer.is_valid():
            try:
                teacher = Teacher.objects.get(email=serializer.validated_data['email'])
                lesson = LessonContract.objects.get(lesson=serializer.validated_data['lesson'],
                                                    learning_objective=serializer.validated_data['learning_objective'])
                app = StudyContract.objects.create(teacher=teacher, lesson_contact=lesson)
                app.save()
                return Response(SerializerResponseContext, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=LessonEvaluationSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
    # description="Пример API для обработки данных",
)
class LessonEvaluation(APIView):
    # permission_classes = [AllowAny]

    def post(self, request):
        serializer = LessonEvaluationSerializer(data=request.data)
        if serializer.is_valid():
            try:
                calendar = CalendarService.get_calendar_teacher(
                    serializer.validated_data['datatime'],
                    serializer.validated_data['email_teacher'],
                    serializer.validated_data['lesson'],
                    serializer.validated_data['learning_objective'],
                )
                if not calendar.client == None:
                    calendar.estimation = serializer.validated_data['rating']
                    calendar.save()  # !!!! добавить сохраниеи рейтинга и поддержку лучшего учителя и максимального числа заказов
                    Teacher.objects.get(email=serializer.validated_data['email_teacher']).update_rating_cache()
                    return Response(SerializerResponseContext, status=status.HTTP_201_CREATED)
                else:
                    context = SerializerResponseContextError.copy()
                    context.update({"errorText": "This tutorial doesn't have a client"})
                    return Response(context, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[GetScheduleTeacherSerializer],
    responses={
        200: GetScheduleTeacherSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class GetScheduleFutureTeacher(APIView):
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = GetScheduleTeacherSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                teacher = Teacher.objects.get(email=serializer.validated_data['email_teacher'])
                context = SerializerResponseContext.copy()
                data_param = serializer.validated_data['current_date']
                if data_param == None:
                    data_param = datetime.now()
                start_date = data_param.replace(day=1) - timedelta(days=6)
                end_date = data_param.replace(day=1) + timedelta(
                    days=calendar.monthrange(data_param.year, data_param.month)[1]) + timedelta(
                    days=6)  # Конец текущего месяца
                schedule_data = get_teacher_schedule_future_range(teacher.id, start_date, end_date)
                context.update({"data": schedule_data})
                return Response(context, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=GetFLNameTeacherSerializer,
    responses={
        200: GetFLNameTeacherSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class GetFLNameTeacher(APIView):
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = GetFLNameTeacherSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email_teacher'])
                context = SerializerResponseContext.copy()
                context.update(
                    {"data": {
                        "first_name": client.username,
                        "last_name": client.last_name,
                    }})
                return Response(SerializerResponseContext, status=status.HTTP_201_CREATED)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=AvatarLoadingTeacherSerializer,
    responses={
        200: GetAvatarUrlTeacherSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class AvatarLoadingTeacher(APIView):
    def post(self, request):
        serializer = AvatarLoadingTeacherSerializer(data=request.data)
        if serializer.is_valid():
            try:
                email_teacher = serializer.validated_data['email_teacher']
                teacher = Teacher.objects.get(email=email_teacher)
                teacher.avatar = serializer.validated_data['file']
                teacher.save()
                context = SerializerResponseContext.copy()
                context.update({"data": {"url": request.build_absolute_uri(teacher.avatar.url)}})
                return Response(context, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[GetAvatarUrlTeacherSerializer],
    responses={
        200: GetAvatarUrlTeacherSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class GetAvatarUrlTeacher(APIView):
    def get(self, request):
        serializer = GetAvatarUrlTeacherSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                email_teacher = serializer.validated_data['email_teacher']
                teacher = Teacher.objects.get(email=email_teacher)
                context = SerializerResponseContext.copy()
                context.update({"data": {"url": request.build_absolute_uri(teacher.avatar.url)}})
                return Response(context, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[GetTeacherBestSerializer],
    responses={
        200: GetTeacherBestSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class GetTeacherBest(APIView):
    def get(self, request):
        serializer = GetTeacherBestSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                teacher = Teacher.objects.order_by("cached_computed_rating")[
                    serializer.validated_data['count_teacher']].value_list('email')
                context = SerializerResponseContext.copy()
                context.update({"data": teacher})
                return Response(context, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[DeleteCalendarSerializer],
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class DeleteCalendar(APIView):
    def get(self, request):
        serializer = DeleteCalendarSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                err = CalendarService.delete_lesson_contact(email_teacher=serializer.validated_data['email_teacher'],
                                                            lesson=serializer.validated_data['lesson'],
                                                            learning_objective=serializer.validated_data[
                                                                'learning_objective'])
                if not err == None:
                    context = SerializerResponseContextError.copy()
                    context["errorText"].update({"global": [str(err)]})
                    return Response(context, status=status.HTTP_400_BAD_REQUEST)
                return Response(SerializerResponseContext, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[GetInvoiceSerializer],
    responses={
        200: GetInvoiceSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class GetInvoice(APIView):
    def get(self, request):
        serializer = GetInvoiceSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                context = SerializerResponseContext.copy()
                teacher = Teacher.objects.get(email=serializer.validated_data['email_teacher'])
                if teacher.invoice is not None:
                    context.update({"data": teacher.invoice})
                else:
                    getinvoice = InvoiceActual.get_instance()
                    context.update({"data": getinvoice.actual_invoice.invoice})
                    getinvoice.actual_invoice = Invoice.objects.get(
                        id=(getinvoice.actual_invoice.id % Invoice.objects.count() + 1))
                    getinvoice.save()
                    teacher.invoice = getinvoice.actual_invoice
                    teacher.save()
                return Response(context, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


# admin -------------------------------------------------------------------------------
@extend_schema(
    parameters=[GetScheduleSerializer],
    responses={
        200: GetScheduleTeacherSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class GetAllScheduleTeacher(APIView):
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = GetScheduleSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                teacher = Teacher.objects.get(email=serializer.validated_data['email_teacher'])
                context = SerializerResponseContext.copy()
                context.update(
                    {"data": [i.datatime for i in Calendar.objects.filter(teacher=teacher).order_by("datatime")]})
                return Response(context, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)
