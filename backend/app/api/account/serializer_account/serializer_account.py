from django.db import models
from rest_framework import serializers

from app.model.models_account import LessonContract
from app.serializer import SerializerResponse


class LinkClientTeacherSerializer(serializers.Serializer):
    email_client = serializers.EmailField()
    email_teacher = serializers.EmailField()

class GetAllApplicationSerializer(serializers.Serializer):
    # Добавляем choices для отображения в API
    lesson = serializers.ChoiceField(choices=LessonContract.LESSON_CHOICES)
    learning_objective = serializers.ChoiceField(choices=LessonContract.LEARNING_CHOICES)


class LinkApplicationSerializer(GetAllApplicationSerializer):
    email = serializers.EmailField()



class LinkCalendarClientSerializer(GetAllApplicationSerializer):
    email_client = serializers.EmailField()
    email_teacher = serializers.EmailField()
    datatime = serializers.DateTimeField()


class GetAllApplicationListSerializer(serializers.Serializer):
    # Добавляем choices для отображения в API
    lesson = serializers.ChoiceField(choices=LessonContract.LESSON_CHOICES)
    learning_objective = serializers.ListField(child=serializers.ChoiceField(choices=LessonContract.LEARNING_CHOICES))
class CreatDataCalendarSerializer(GetAllApplicationSerializer):
    email_teacher = serializers.EmailField()
    datatime = serializers.DateTimeField()
    container = serializers.ListField(child=GetAllApplicationListSerializer())

class GetScheduleSerializer(serializers.Serializer):
    email_client = serializers.EmailField()
    current_date = serializers.DateField()


class GetScheduleTeacherSerializer(serializers.Serializer):
    email_teacher = serializers.EmailField()
    current_date = serializers.DateTimeField()


class ScheduleDataField(serializers.Serializer):
    data = serializers.DateField()
    times_lessons = serializers.ListField(child=serializers.TimeField())


class GetScheduleTeacherSerializerResponse(SerializerResponse):
    data = serializers.ListField(child=ScheduleDataField())


class GetScheduleDataField(GetAllApplicationSerializer):
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)

    before = serializers.ListField(child=ScheduleDataField())
    after = serializers.ListField(child=ScheduleDataField())
    available = serializers.ListField(child=ScheduleDataField())

class GetScheduleSerializerResponse(SerializerResponse):
    data = serializers.ListField(child=GetScheduleDataField())


class GetFLNameField(serializers.Serializer):
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)


class GetPersonalInfoSerializerResponse(SerializerResponse):
    data = GetFLNameField()


class GetPersonalInfoSerializer(serializers.Serializer):
    email_client = serializers.EmailField()


class GetFLNameTeacherField(serializers.Serializer):
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)


class GetFLNameTeacherSerializerResponse(SerializerResponse):
    data = GetFLNameField()


class GetFLNameTeacherSerializer(serializers.Serializer):
    email_teacher = serializers.EmailField()


class GetTheClientsTeachersSerializer(serializers.Serializer):
    email_client = serializers.EmailField()


class GetTheClientsTeachersField(serializers.Serializer):
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)
    lesson = serializers.ChoiceField(choices=LessonContract.LESSON_CHOICES)
    email = serializers.EmailField()
    # def get_lesson(self, obj):
    #     return dict(StudyContract.LESSON_CHOICES).get(obj['lesson'], obj['lesson'])


class GetTheClientsTeachersSerializerResponse(SerializerResponse):
    data = serializers.ListField(child=GetTheClientsTeachersField())


class GetCountBookingsSerializer(serializers.Serializer):
    email_client = serializers.EmailField()


class GetCountBookingsSerializerResponse(SerializerResponse):
    data = serializers.IntegerField()


class DeleteLinkCalendarClientSerializer(serializers.Serializer):
    email_client = serializers.EmailField()
    datatime = serializers.DateTimeField()


class DeleteLinkCalendarClientSerializerResponse(SerializerResponse):
    data = serializers.IntegerField()


class LessonEvaluationSerializer(GetAllApplicationSerializer):
    email_teacher = serializers.EmailField()
    datatime = serializers.DateTimeField()
    rating = serializers.IntegerField(min_value=1, max_value=5)


class AvatarLoadingClientSerializer(serializers.Serializer):
    file = serializers.ImageField()
    email_client = serializers.EmailField()


class GetAvatarUrlClientSerializer(serializers.Serializer):
    email_client = serializers.EmailField()


class GetAvatarUrlClientSerializerResponse(SerializerResponse):
    data = serializers.URLField()


class AvatarLoadingTeacherSerializer(serializers.Serializer):
    file = serializers.ImageField()
    email_teacher = serializers.EmailField()


class GetAvatarUrlTeacherSerializer(SerializerResponse):
    email_teacher = serializers.EmailField()


class GetAvatarUrlTeacherSerializerResponse(SerializerResponse):
    data = serializers.URLField()


class GetTeacherBestSerializer(serializers.Serializer):
    count_teacher = serializers.IntegerField(min_value=1, default=5)


class GetTeacherBestSerializerResponse(SerializerResponse):
    data = serializers.ListField(child=serializers.EmailField())



class DeleteCalendarSerializer(GetAllApplicationSerializer):
    email_teacher = serializers.EmailField()


class GetInvoiceSerializer(serializers.Serializer):
    email_teacher = serializers.EmailField()


class GetInvoiceSerializerResponse(SerializerResponse):
    data = serializers.CharField()

class GetLessonsLearningObjectiveSerializerResponseFiled(serializers.Serializer):
    lerning_objective = serializers.ListField(child=serializers.ChoiceField(choices=LessonContract.LEARNING_CHOICES))
    lesson = serializers.ChoiceField(choices=LessonContract.LESSON_CHOICES)
class GetLessonsLearningObjectiveSerializerResponse(SerializerResponse):
    data = GetLessonsLearningObjectiveSerializerResponseFiled()