from datetime import datetime

from django.core.exceptions import ImproperlyConfigured
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils.timezone import make_aware

from app.model.model import CustomUser
from django.db import models, transaction


class Teacher(CustomUser):
    clients = models.ManyToManyField('Client', blank=True, null=True)
    # --- Новые кэшированные поля ---
    # Можно хранить компоненты или только итоговый рейтинг
    cached_future_booked_count = models.PositiveIntegerField(default=0, editable=False)
    cached_total_future_count = models.PositiveIntegerField(default=0, editable=False)
    cached_rated_lesson_count = models.PositiveIntegerField(default=0, editable=False)
    cached_rating_sum = models.IntegerField(default=0, editable=False)  # Сумма оценок (для легкого пересчета среднего)
    cached_computed_rating = models.FloatField(default=0.0, db_index=True,
                                               editable=False)  # Итоговый рейтинг, индексируем для быстрой сортировки
    alpha = models.FloatField(db_column='rating', default=0.7, blank=True, null=False)
    avatar = models.ImageField(upload_to='teacher_avatar/', default='default.jpg', null=True,
                               blank=True)
    invoice = models.OneToOneField('Invoice', on_delete=models.PROTECT, blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'Teacher'
        ordering = ['id']

    def update_rating_cache(self):
        print("update_rating_cache")
        """Метод для пересчета и сохранения кэшированных значений рейтинга."""
        # Здесь логика расчета, похожая на ту, что в подзапросах,
        # но фильтрующая Calendar по self (этому учителю).
        from django.db.models import Count, Sum, Avg, Q, F  # Импорты внутри, если метод модели
        from django.utils import timezone

        now = timezone.now()
        today = now.date()

        future_lessons = Calendar.objects.filter(teacher=self, time__data__date__gt=today)
        rated_lessons = Calendar.objects.filter(teacher=self, estimation__isnull=False)  # Возможно, добавить <= today

        self.cached_future_booked_count = future_lessons.filter(client__isnull=False).count()
        self.cached_total_future_count = future_lessons.count()

        rating_agg = rated_lessons.aggregate(
            count=Count('id'),
            total_sum=Sum('estimation')
        )
        self.cached_rated_lesson_count = rating_agg['count'] or 0
        self.cached_rating_sum = rating_agg['total_sum'] or 0

        # Расчет итогового рейтинга
        if self.cached_total_future_count > 0:
            future_booking_ratio = (self.cached_future_booked_count * 1.0) / self.cached_total_future_count
        else:
            future_booking_ratio = 0.0

        if self.cached_rated_lesson_count > 0:
            average_estimation = (self.cached_rating_sum * 1.0) / self.cached_rated_lesson_count
        else:
            average_estimation = 0.0

        self.cached_computed_rating = self.alpha * future_booking_ratio + (1.0 - self.alpha) * average_estimation

        # Сохраняем только обновленные поля, чтобы не затереть другие изменения
        # и не вызвать рекурсивные сигналы сохранения (если они есть)
        self.save(update_fields=[
            'cached_future_booked_count',
            'cached_total_future_count',
            'cached_rated_lesson_count',
            'cached_rating_sum',
            'cached_computed_rating'
        ])


class Invoice(models.Model):
    invoice = models.CharField(max_length=50)

    class Meta:
        managed = True
        db_table = 'Invoice'
        ordering = ['id']

    def __str__(self):
        return f"Invoice: {self.invoice}" # Добавим __str__ для удобства


class InvoiceActual(models.Model):
    actual_invoice = models.OneToOneField(
        Invoice,
        on_delete=models.PROTECT,
        default=None,
        null=True,
        blank=True
    )

    class Meta:
        managed = True
        db_table = 'InvoiceActual'

    def save(self, *args, **kwargs):
        #  Перенесем логику создания дефолтного Invoice сюда
        if not self.pk: #  Только при создании нового объекта
            if InvoiceActual.objects.exists():
                raise ImproperlyConfigured("Существует только один объект InvoiceActual")
            # Получаем или создаем дефолтный Invoice.
            default_invoice, created = Invoice.objects.get_or_create(
                pk=1,  # Предполагаем, что вы хотите использовать pk=1
            )
            self.actual_invoice = default_invoice # Присваиваем его actual_invoice
        return super().save(*args, **kwargs)

    @classmethod
    def get_instance(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

class Client(CustomUser):
    email_confirmation = models.BooleanField(db_column='email_confirmation', default=False)
    password_recovery_confirmation = models.BooleanField(db_column='password_recovery_confirmation', default=False)
    email_confirmation_code = models.IntegerField(db_column="email_confirmation_code", null=True)
    password_recovery_confirmation_code = models.IntegerField(db_column="password_confirmation_code", null=True)

    trial_lesson = models.BooleanField(db_column='trial_lesson', default=True)
    count_bookings = models.IntegerField(db_column='count_bookings', default=1,
                                         validators=[MinValueValidator(0), MaxValueValidator(5)])
    # teachers = models.ForeignKey('Teacher', on_delete=models.PROTECT, blank=True, null=True)
    avatar = models.ImageField(upload_to='client_avatar/', default='default.jpg', null=True,
                               blank=True)
    study_contract = models.ManyToManyField('StudyContract', blank=True, null=True)# так как каждому клинту приадлежит несокльо наборов и у каждого набра несоклько клиентов( учитель может вести IT у нескольких клиентов)

    class Meta:
        managed = True
        db_table = 'Client'


class StudyContract(models.Model):
    lesson_contact = models.OneToOneField('LessonContract', on_delete=models.PROTECT, db_index=True)
    teacher = models.OneToOneField('Teacher',related_name='study_contract', on_delete=models.PROTECT, db_index=True)

    class Meta:
        managed = True
        db_table = 'StudyContract'
        constraints = [
            models.UniqueConstraint(fields=['lesson_contact', 'teacher'], name='unique_teacher_contact')
        ]


class LessonContract(models.Model):
    LESSON_CHOICES = (
        ("IT", "IT"),
        ("Math", "Math"),
        ("Chemistry", "Chemistry"),
        ("Biology", "Biology"),
        ("Russian", "Russian"),
        ("Physics", "Physics"),
    )
    lesson = models.CharField(max_length=10, choices=LESSON_CHOICES)
    LEARNING_CHOICES = (
        ('OGE', 'OGE'),
        ('EGE', 'EGE'),
        ('OLI', 'OLI'),
        ('EST', 'EST'),
        ('LEA', 'LEA'),
    )
    learning_objective = models.CharField(max_length=3, choices=LEARNING_CHOICES)

    # clients = models.ManyToManyField(Client, related_name="client_applications")
    # teacher = models.ManyToManyField(Teacher, related_name="teacher_applications")

    class Meta:
        managed = True
        db_table = 'LessonContract'


def custom_delete_time(instance, using, **kwargs):
    """ Удаляет CalendarTime, если он не используется другими записями Calendar. """
    if not Calendar.objects.filter(time=instance).exists():
        instance.delete(using=using)


def custom_delete_data(instance, using, **kwargs):
    """ Удаляет CalendarData, если у неё больше нет связанных CalendarTime. """
    if not CalendarTime.objects.filter(data=instance).exists():
        instance.delete(using=using)


class CalendarData(models.Model):
    date = models.DateField(unique=True, db_index=True)

    class Meta:
        db_table = 'CalendarData'


class CalendarTime(models.Model):
    data = models.ForeignKey(CalendarData, on_delete=custom_delete_data, db_index=True)
    time = models.TimeField()

    class Meta:
        db_table = 'CalendarTime'
        unique_together = ('data', 'time')


class Calendar(models.Model):
    time = models.ForeignKey(CalendarTime, on_delete=custom_delete_time, db_index=True)
    client = models.ForeignKey('Client', on_delete=models.PROTECT, blank=True, null=True, default=None,
                                  db_index=True)
    lesson_contact = models.ForeignKey('LessonContract', on_delete=models.PROTECT, db_index=True, blank=True, null=True)
    teacher = models.ForeignKey('Teacher', on_delete=models.PROTECT, db_index=True)
    estimation = models.IntegerField(db_column='estimation', blank=True, null=True)

    class Meta:
        db_table = 'Calendar'
        constraints = [
            models.UniqueConstraint(fields=['time', 'client', 'teacher'], name='unique_calendar')
        ]


class CalendarService:
    @staticmethod
    @transaction.atomic  # Гарантируем целостность данных
    def add_calendar_entry(dt: datetime, email_teacher, lesson, learning_objective):
        try:
            lesson_contact = LessonContract.objects.get(lesson=lesson, learning_objective=learning_objective)
            teacher = Teacher.objects.get(email=email_teacher)
            date_obj,if_date_obj = CalendarData.objects.get_or_create(date=dt.date())
            if if_date_obj:
                date_obj.save()
            time_obj, if_time_obj = CalendarTime.objects.get_or_create(data=date_obj, time=dt.time())
            if if_time_obj:
                time_obj.save()
            created = None
            if not Calendar.objects.filter(time=time_obj, teacher=teacher).exists():
                # Создаём запись в Calendar
                created = Calendar.objects.create(
                    time=time_obj,
                    lesson_contact=lesson_contact,
                    teacher=teacher,
                )
            else:
                created = Calendar.objects.get(time=time_obj, teacher=teacher)
                created.lesson_contact.add(lesson_contact)
            created.save()
            return created
        except Exception as e:
            print(e)

    @staticmethod
    def get_calendar_client(dt: datetime, email_client):
        try:
            client = Client.objects.get(email=email_client)
            # Получаем объект CalendarData по дате
            date_obj = CalendarData.objects.get(date=dt.date())

            # Получаем объект CalendarTime по дате и времени
            time_obj = CalendarTime.objects.get(data=date_obj, time=dt.time())

            # Получаем запись в Calendar
            calendar_client = Calendar.objects.get(time=time_obj, client=client)
            return calendar_client
        except (CalendarData.DoesNotExist, CalendarTime.DoesNotExist):
            return None  # Если записи нет, возвращаем None

    @staticmethod
    def get_calendar_teacher(dt: datetime, email_teacher, lesson, learning_objective):
        try:
            lesson_contact = LessonContract.objects.get(lesson=lesson, learning_objective=learning_objective)
            teacher = Teacher.objects.get(email=email_teacher)
            # Получаем объект CalendarData по дате
            date_obj = CalendarData.objects.get(date=dt.date())

            # Получаем объект CalendarTime по дате и времени
            time_obj = CalendarTime.objects.get(data=date_obj, time=dt.time())

            # Получаем запись в Calendar
            calendar_teacher = Calendar.objects.get(time=time_obj, teacher=teacher, lesson_contact=lesson_contact)
            return calendar_teacher
        except (CalendarData.DoesNotExist, CalendarTime.DoesNotExist):
            return None  # Если записи нет, возвращаем None

    @staticmethod
    def delete_lesson_contact(email_teacher, lesson, learning_objective):
        try:
            teacher = Teacher.objects.get(email=email_teacher)
            lesson_contact = LessonContract.objects.get(lesson=lesson, learning_objective=learning_objective)
            calendar = Calendar.objects.get(teacher=teacher)
            calendar.lesson_contact.get(lesson_contact=lesson_contact).delete()
            calendar.save()
            if calendar.lesson_contact == None:
                calendar.delete()
                calendar.save()
            return None
        except Exception as e:
            return e
