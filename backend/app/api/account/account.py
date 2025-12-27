import calendar
from datetime import timedelta, datetime

from django.db.models.functions import TruncDate
from drf_spectacular.utils import extend_schema
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from app.api.account.serializer_account.serializer_account import *
from app.model.models_account import LessonContract, Teacher, CalendarService, StudyContract
from app.serializer import SerializerResponseContext, SerializerResponse, SerializerResponseContextError, Serializer400, \
    Serializer404
from app.models import Client
from functions.fun_db import get_client_schedule_range, get_lessons_learning_objective


@extend_schema(
    request=LinkApplicationSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class LinkStudyContractClient(APIView):
    # permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = LinkApplicationSerializer(data=request.data)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email'])
                lesson = LessonContract.objects.get(lesson=serializer.validated_data['lesson'],
                                                    learning_objective=serializer.validated_data['learning_objective'])
                teacher = StudyContract.objects.filter(
                    lesson_contact=lesson
                    # Предполагается, что в LessonContract есть ForeignKey на Lesson с именем `lesson`
                ).select_related('teacher').order_by('teacher__cached_computed_rating').first().teacher
                app = StudyContract.objects.get(lesson_contact=lesson, teacher=teacher)
                client.study_contract.add(app)
                # client.teachers.add(teacher)
                teacher.clients.add(client)
                teacher.save()
                teacher.update_rating_cache()
                client.save()
                return Response(SerializerResponseContext, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=LinkCalendarClientSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class LinkCalendarClient(APIView):
    # permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = LinkCalendarClientSerializer(data=request.data)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email_client'])
                if client.count_bookings != 0:
                    calendar = CalendarService.get_calendar_teacher(serializer.validated_data['datatime'],
                                                                    serializer.validated_data['email_teacher'],
                                                                    serializer.validated_data['lesson'],
                                                                    serializer.validated_data['learning_objective'])
                    if calendar is None:
                        context = SerializerResponseContextError.copy()
                        context["errorText"].update({"global": ["The teacher is not available at the selected time"]})
                        return Response(context, status=status.HTTP_400_BAD_REQUEST)
                    calendar.client = client
                    calendar.save()
                    client.count_bookings = client.count_bookings - 1
                    client.save()
                    Teacher.objects.get(email=serializer.validated_data['email_teacher']).update_rating_cache()
                    return Response(SerializerResponseContext, status=status.HTTP_200_OK)
                else:
                    context = SerializerResponseContextError.copy()
                    context["errorText"].update({"global": ["You have no booking"]})
                    return Response(context, status=status.HTTP_400_BAD_REQUEST)  # поменять код ошибкы
            except Exception as e:
                context = SerializerResponseContextError.copy()
                print(e)
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=CreatDataCalendarSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class CreatDataCalendar(APIView):
    # permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = CreatDataCalendarSerializer(data=request.data)
        if serializer.is_valid():
            try:
                for lesson in serializer.validated_data['lessons']:
                    for learning_objective in serializer.validated_data['learning_objectives']:
                        CalendarService.add_calendar_entry(serializer.validated_data['datatime'],
                                                           serializer.validated_data['email_teacher'],
                                                           lesson,
                                                           learning_objective, )
                Teacher.objects.get(email=serializer.validated_data['email_teacher']).update_rating_cache()
                return Response(SerializerResponseContext, status=status.HTTP_201_CREATED)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[GetPersonalInfoSerializer],
    responses={
        200: GetPersonalInfoSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class GetPersonalInfo(APIView):
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = GetPersonalInfoSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email_client'])
                context = SerializerResponseContext.copy()
                context.update(
                    {"data": {
                        "first_name": client.first_name,
                        "last_name": client.last_name,
                        "phonenumbers": client.phonenumbers,
                        "birthdate": client.birthdate,
                    }})
                return Response(context, status=status.HTTP_201_CREATED)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[GetScheduleSerializer],
    responses={
        200: GetScheduleSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class GetSchedule(APIView):
    # permission_classes = [IsAuthenticated]

    def get(self, request):

        print(request.GET)
        serializer = GetScheduleSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email_client'])
                context = SerializerResponseContext.copy()
                data_param = serializer.validated_data['current_date']
                if data_param == None:
                    data_param = datetime.now()
                start_date = data_param.replace(day=1) - timedelta(days=6)
                mid_date = data_param + timedelta(hours=24)
                end_date = data_param.replace(day=1) + timedelta(
                    days=calendar.monthrange(data_param.year, data_param.month)[1]) + timedelta(
                    days=6)  # Конец текущего месяца
                data = get_client_schedule_range(client.id, start_date, mid_date, end_date)
                context.update({"data": data})
                return Response(context, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[GetCountBookingsSerializer],
    responses={
        200: GetCountBookingsSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class GetCountBookings(APIView):
    def get(self, request):
        serializer = GetCountBookingsSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                count_bookings = Client.objects.get(email=serializer.validated_data['email_client']).count_bookings
                context = SerializerResponseContext.copy()
                context.update(
                    {"data": count_bookings}
                )
                return Response(context, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[],
    responses={
        200: GetLessonsLearningObjectiveSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class GetLessonsLearningObjective(APIView):
    def get(self, request):
        try:
            context = SerializerResponseContext.copy()
            context.update(
                {"data": get_lessons_learning_objective()}
            )
            return Response(context, status=status.HTTP_200_OK)
        except Exception as e:
            context = SerializerResponseContextError.copy()
            context["errorText"].update({"global": [str(e)]})
            return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[DeleteLinkCalendarClientSerializer],
    responses={
        200: DeleteLinkCalendarClientSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class DeleteLinkCalendarClient(APIView):
    def delete(self, request):
        serializer = DeleteLinkCalendarClientSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                if serializer.validated_data['datatime'] < timezone.now() + timedelta(hours=24):
                    client = Client.objects.get(email=serializer.validated_data['email_client'])
                    calendar = CalendarService.get_calendar_client(serializer.validated_data['datatime'],
                                                                   serializer.validated_data['email_client'])
                    client.count_bookings += 1
                    client.save()
                    calendar.client = None
                    calendar.save()
                    calendar.study_contract.teacher.update_rating_cache()
                    return Response(SerializerResponseContext, status=status.HTTP_200_OK)
                else:
                    context = SerializerResponseContextError.copy()
                    context["errorText"].update({"datatime": ["You can delete it no later than 24 hours before class"]})
                    return Response(context, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    request=AvatarLoadingClientSerializer,
    responses={
        200: GetAvatarUrlClientSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class AvatarLoadingClient(APIView):
    def post(self, request):
        print(request.data)
        serializer = AvatarLoadingClientSerializer(data=request.data)
        if serializer.is_valid():
            try:
                email_client = serializer.validated_data['email_client']
                client = Client.objects.get(email=email_client)
                client.avatar = serializer.validated_data['file']
                client.save()
                context = SerializerResponseContext.copy()
                context.update({"data": {"url": request.build_absolute_uri(client.avatar.url)}})
                return Response(context, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[GetAvatarUrlClientSerializer],
    responses={
        200: GetAvatarUrlClientSerializerResponse,
        400: Serializer400,
        404: Serializer404
    },

)
class GetAvatarUrlClient(APIView):
    def get(self, request):
        serializer = GetAvatarUrlClientSerializer(data=request.GET)
        if serializer.is_valid():
            try:
                email_client = serializer.validated_data['email_client']
                client = Client.objects.get(email=email_client)
                context = SerializerResponseContext.copy()
                context.update({"data": {"url": request.build_absolute_uri(client.avatar.url)}})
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
    request=LinkClientTeacherSerializer,
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class LinkClientTeacher(APIView):
    # permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = LinkClientTeacherSerializer(data=request.data)
        if serializer.is_valid():
            try:
                client = Client.objects.get(email=serializer.validated_data['email_client'])
                teacher = Teacher.objects.get(email=serializer.validated_data['email_teacher'])
                teacher.clients.add(client)
                teacher.save()
                return Response(SerializerResponseContext, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)


@extend_schema(
    parameters=[GetAllApplicationSerializer],
    responses={
        200: SerializerResponse,
        400: Serializer400,
        404: Serializer404
    },
)
class GetAllStudyContract(APIView):
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = GetAllApplicationSerializer(data=request.data)
        if serializer.is_valid():
            try:
                app = LessonContract.objects.get(lesson=serializer.validated_data['lesson'],
                                                 learning_objective=serializer.validated_data['learning_objective'])
                context = SerializerResponseContext.copy()
                listapp = [i.email for i in app.clients.all()]
                context.update({"data": listapp})
                return Response(context, status=status.HTTP_200_OK)
            except Exception as e:
                context = SerializerResponseContextError.copy()
                context["errorText"].update({"global": [str(e)]})
                return Response(context, status=status.HTTP_400_BAD_REQUEST)
        context = SerializerResponseContextError.copy()
        context.update({"errorText": serializer.errors})
        return Response(context, status=status.HTTP_400_BAD_REQUEST)
