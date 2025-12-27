import json
from collections import defaultdict
from datetime import timedelta, datetime
from itertools import groupby

from django.contrib.postgres.aggregates import ArrayAgg, JSONBAgg
from django.db import connection
from django.db.models.functions import Coalesce

from app.model.models_account import Calendar, Teacher, LessonContract
from django.db.models import (
    Count, Avg, F, FloatField, ExpressionWrapper, Value, Case, When, Subquery, OuterRef, Model, Aggregate, CharField, Q
)
from django.contrib.postgres.aggregates import StringAgg
from django.utils import timezone
from django.db import models, transaction
from django.db.models.functions import JSONObject
from datetime import date, time
from collections import defaultdict

def get_teacher_schedule_range_pg(teacher_id, start_date, end_date):
    data = (
        Calendar.objects
        .filter(
            teacher_id=teacher_id,
            time__data__date__range=(start_date, end_date)
        )
        .annotate(date=F("time__data__date"))
        .values("date")
        .annotate(
            times=JSONBAgg(
                JSONObject(
                    time="time__time",
                    lesson="lesson_contact__lesson",
                    learning_objective="lesson_contact__learning_objective",
                )
            )
        )
        .order_by("date")
    )

    # Результат уже в нужном формате
    return list(data)


def get_teacher_schedule_future_range_pg(teacher_id, start_date, end_date):
    data = (
        Calendar.objects
        .filter(
            client_id=None,
            teacher_id=teacher_id,
            time__data__date__range=(start_date, end_date)
        )
        .annotate(date=F("time__data__date"))
        .values("date")
        .annotate(
            times=JSONBAgg(
                JSONObject(
                    time="time__time",
                    lesson="lesson_contact__lesson",
                    learning_objective="lesson_contact__learning_objective",
                )
            )
        )
        .order_by("date")
    )

    # Результат уже в нужном формате
    return list(data)


def get_teacher_schedule_future_range_sqlite(teacher_id, start_date, end_date):
    records = (
        Calendar.objects
        .filter(
            teacher_id=teacher_id,
            client_id=None,
            time__data__date__range=(start_date, end_date)
        )
        .select_related("time", "lesson_contact")  # Оптимизация (меньше запросов)
        .values(
            "time__data__date",
            "time__time",
            "lesson_contact__lesson",
            "lesson_contact__learning_objective",
        )
        .order_by("time__data__date", "time__time")
    )

    # Группируем по дате в Python (быстро, т.к. данные уже отсортированы)
    grouped_data = defaultdict(list)

    for record in records:
        date = record["time__data__date"]
        grouped_data[date].append({
            "time": record["time__time"],
            "lesson": record["lesson_contact__lesson"],
            "learning_objective": record["lesson_contact__learning_objective"],
        })

    # Преобразуем в нужный формат
    result = [
        {"date": date, "times_lessons": times}
        for date, times in grouped_data.items()
    ]

    return result


def get_teacher_schedule_future_range(client_id, start_date, end_date):
    if connection.vendor == 'postgresql':
        return get_teacher_schedule_future_range_pg(client_id, start_date, end_date)
    else:  # SQLite, MySQL и другие
        return get_teacher_schedule_future_range_sqlite(client_id, start_date, end_date)


def get_teacher_schedule_range(client_id, start_date, end_date):
    if connection.vendor == 'postgresql':
        return get_teacher_schedule_range_pg(client_id, start_date, end_date)
    else:  # SQLite, MySQL и другие
        return get_teacher_schedule_range_sqlite(client_id, start_date, end_date)


def get_teacher_schedule_range_sqlite(teacher_id, start_date, end_date):
    records = (
        Calendar.objects
        .filter(
            teacher_id=teacher_id,
            time__data__date__range=(start_date, end_date)
        )
        .select_related("time", "lesson_contact")  # Оптимизация (меньше запросов)
        .values(
            "time__data__date",
            "time__time",
            "lesson_contact__lesson",
            "lesson_contact__learning_objective",
        )
        .order_by("time__data__date", "time__time")
    )

    # Группируем по дате в Python (быстро, т.к. данные уже отсортированы)
    grouped_data = defaultdict(list)

    for record in records:
        date = record["time__data__date"]
        grouped_data[date].append({
            "time": record["time__time"],
            "lesson": record["lesson_contact__lesson"],
            "learning_objective": record["lesson_contact__learning_objective"],
        })

    # Преобразуем в нужный формат
    result = [
        {"date": date, "times_lessons": times}
        for date, times in grouped_data.items()
    ]

    return result


def get_client_schedule_pg_range(client_id, start_date, today, end_date):

    query = """
    WITH schedule_entries AS (
        -- Шаг 1: Выбираем все релевантные записи календаря для учителей клиента
        SELECT
            cal.teacher_id,
            cal.client_id,
            tm.data_date AS "date", -- Предполагая, что у вас есть поля time и data_date
            tm.time_value AS "time", -- и time_value в таблице времени
            CASE
                WHEN cal.client_id = %(client_id)s AND tm.data_date < %(today)s THEN 'before'
                WHEN cal.client_id = %(client_id)s AND tm.data_date >= %(today)s THEN 'after'
                WHEN cal.client_id IS NULL THEN 'available'
            END AS status
        FROM
            your_app_calendar cal -- Замените на имя вашей таблицы Calendar
        JOIN
            your_app_time tm ON cal.time_id = tm.id -- Замените на имя таблицы Time
        WHERE
            cal.teacher_id IN (SELECT teacher_id FROM your_app_teacher_clients WHERE client_id = %(client_id)s) -- Замените на имя связующей таблицы
            AND tm.data_date BETWEEN %(start_date)s AND %(end_date)s
    ),
    daily_times AS (
        -- Шаг 2: Группируем время по датам для каждого статуса
        SELECT
            teacher_id,
            status,
            jsonb_build_object(
                'date', date,
                'times', jsonb_agg("time" ORDER BY "time")
            ) AS day_schedule
        FROM schedule_entries
        WHERE status IS NOT NULL
        GROUP BY teacher_id, status, "date"
    ),
    teacher_schedule AS (
         -- Шаг 3: Агрегируем все расписания по каждому учителю
        SELECT
            t.id AS teacher_id,
            jsonb_build_object(
                'first_name', t.first_name,
                'last_name', t.last_name,
                'subject', t.study_contract.lesson_contact.lesson,
                'before',    COALESCE(jsonb_agg(dt.day_schedule) FILTER (WHERE dt.status = 'before'), '[]'::jsonb),
                'after',     COALESCE(jsonb_agg(dt.day_schedule) FILTER (WHERE dt.status = 'after'), '[]'::jsonb),
                'available', COALESCE(jsonb_agg(dt.day_schedule) FILTER (WHERE dt.status = 'available'), '[]'::jsonb)
            ) AS teacher_data
        FROM your_app_teacher t -- Замените на имя вашей таблицы Teacher
        LEFT JOIN daily_times dt ON t.id = dt.teacher_id
        WHERE t.id IN (SELECT teacher_id FROM your_app_teacher_clients WHERE client_id = %(client_id)s)
        GROUP BY t.id
    )
    -- Шаг 4: Собираем всех учителей в один JSON-массив
    SELECT COALESCE(jsonb_agg(ts.teacher_data), '[]'::jsonb)
    FROM teacher_schedule ts;
    """

    with connection.cursor() as cursor:
        cursor.execute(query, {
            'client_id': client_id,
            'start_date': start_date,
            'end_date': end_date,
            'today': today,
        })
        # Запрос возвращает одну строку с одним полем (JSON)
        result = cursor.fetchone()[0]

    return result



def get_client_schedule_range(client_id, start_date, mid_time, end_date):
    if connection.vendor == 'postgresql':
        return get_client_schedule_pg_range(client_id, start_date, mid_time, end_date)
    else:  # SQLite, MySQL и другие
        return get_client_schedule_range_sqlite(client_id, start_date, mid_time, end_date)


def get_client_schedule_range_sqlite(client_id, start_date, today, end_date):
    """
    Retrieves and optimizes a client's schedule within a date range,
    grouping by teacher and subject with minimal Python processing by prioritizing DB operations.
    """

    # Step 1: Form a single, efficient query to the database
    # The query retrieves a flat, pre-categorized, and sorted list of records.

    # Efficiently get the IDs of the client's teachers
    teacher_ids = list(Teacher.objects.filter(clients__id=client_id).values_list('id', flat=True))

    if not teacher_ids:
        return []

    # Main query
    records = Calendar.objects.filter(
        # Select records belonging to the client OR available to all
        Q(client_id=client_id) | Q(client_id__isnull=True),
        # Filter by the client's teachers
        teacher_id__in=teacher_ids,
        # Filter by the specified date range
        time__data__date__range=(start_date, end_date),
    ).annotate(
        # Create a 'status' field in the database using a CASE statement
        status=Case(
            When(client_id=client_id, time__data__date__lt=today, then=Value('before')),
            When(client_id=client_id, time__data__date__gte=today, then=Value('after')),
            When(client_id__isnull=True, then=Value('available')),
            output_field=CharField()
        ),
        # Create aliases for related fields to fetch them in a single query
        teacher_first_name=F('teacher__first_name'),
        teacher_last_name=F('teacher__last_name'),
        # --- FIX APPLIED HERE ---
        # Get the subject and learning objective directly from the LessonContract
        # associated with the Calendar entry.
        subject=F('lesson_contact__lesson'),
        learning_objective=F('lesson_contact__learning_objective'),
        event_date=F('time__data__date'),
        event_time=F('time__time')
    ).values(
        # Select only the necessary fields
        'teacher_id', 'teacher_first_name', 'teacher_last_name', 'subject', 'learning_objective',
        'status', 'event_date', 'event_time'
    ).order_by(
        # Critical sorting for efficient grouping in Python!
        'teacher_first_name', 'teacher_last_name', 'subject', 'learning_objective', 'status', 'event_date'
    )

    # Step 2: Group the perfectly prepared data in Python
    # This process is very fast as it iterates over a pre-sorted list.

    response = []
    # Group by teacher and their specific subject offering
    for teacher_key, teacher_records in groupby(records, key=lambda r: (
            r['teacher_id'], r['teacher_first_name'], r['teacher_last_name'], r['subject'], r['learning_objective'])):

        teacher_data = {
            'first_name': teacher_key[1],
            'last_name': teacher_key[2],
            'subject': f"{teacher_key[3]}",  # Combine for a descriptive subject
            'before': [],
            'after': [],
            'available': []
        }

        # Group the teacher's records by status ('before', 'after', 'available')
        for status, status_records in groupby(teacher_records, key=lambda r: r['status']):
            # Group the status records by date
            for date, date_records in groupby(status_records, key=lambda r: r['event_date']):
                teacher_data[status].append({
                    'date': date.isoformat(),
                    'times': [r['event_time'].strftime('%H:%M') for r in date_records]
                })

        response.append(teacher_data)

    return response

# --- Service function to calculate and sort teachers ---

def get_sorted_teachers_by_custom_rating():
    """
    Calculates a custom rating for each teacher and returns a QuerySet
    of teachers sorted by this rating in ascending order.

    The rating formula is:
    rating = alpha * (future_booked_lessons / total_future_lessons) + (1 - alpha) * average_lesson_estimation

    Where:
    - alpha: Teacher-specific value (default 0.7).
    - future_booked_lessons: Count of Calendar entries for the teacher with a date > today and a client assigned.
    - total_future_lessons: Count of all Calendar entries for the teacher with a date > today.
    - average_lesson_estimation: Average 'estimation' value from Calendar entries for the teacher where estimation is not null.

    Returns:
        QuerySet[Teacher]: A Django QuerySet of Teacher objects, ordered by 'computed_rating'.
                          Each Teacher object in the QuerySet will have an additional
                          attribute 'computed_rating'.
    """
    now = timezone.now()
    today = now.date()  # Use only the date for comparison with CalendarData.date

    # --- Subqueries using OuterRef to link to the main Teacher query ---

    # 1. Subquery to count future lessons booked by a client
    future_booked_sq = Subquery(
        Calendar.objects.filter(
            teacher=OuterRef('pk'),  # Link to the Teacher in the outer query
            client__isnull=False,  # Ensure a client is assigned (booked)
            time__data__date__gt=today  # Ensure the lesson date is in the future
        ).values('teacher')  # Group by teacher (needed for annotate)
        .annotate(count=Count('id'))  # Count the matching Calendar entries
        .values('count'),  # Select only the count
        output_field=models.IntegerField()  # Specify the output type
    )

    # 2. Subquery to count total future lessons (booked or available)
    total_future_sq = Subquery(
        Calendar.objects.filter(
            teacher=OuterRef('pk'),  # Link to the Teacher in the outer query
            time__data__date__gt=today  # Ensure the lesson date is in the future
        ).values('teacher')  # Group by teacher
        .annotate(count=Count('id'))  # Count all future slots for the teacher
        .values('count'),  # Select only the count
        output_field=models.IntegerField()  # Specify the output type
    )

    # 3. Subquery to calculate the average estimation (rating) from past/present lessons
    #    Assumption: Only lessons that have occurred or are occurring can be rated.
    #    We filter only for non-null estimations. If needed, add `time__data__date__lte=today`.
    avg_rating_sq = Subquery(
        Calendar.objects.filter(
            teacher=OuterRef('pk'),  # Link to the Teacher in the outer query
            estimation__isnull=False  # Only consider lessons that have been rated
            # Optional: Add date filter if ratings for future lessons are possible but shouldn't count
            # time__data__date__lte=today
        ).values('teacher')  # Group by teacher
        .annotate(avg=Avg('estimation'))  # Calculate the average estimation
        .values('avg'),  # Select only the average
        output_field=models.FloatField()  # Specify the output type
    )

    # --- Main Query ---
    teachers_with_rating = Teacher.objects.annotate(
        # Use Coalesce to provide default values (0 or 0.0) if a subquery returns None
        # (e.g., a teacher has no future lessons or no rated lessons)
        future_booked_count=Coalesce(future_booked_sq, Value(0)),
        total_future_count=Coalesce(total_future_sq, Value(0)),
        average_estimation=Coalesce(avg_rating_sq, Value(0.0), output_field=FloatField())
    ).annotate(
        # Calculate the future booking ratio, handling division by zero
        future_booking_ratio=Case(
            When(total_future_count=0, then=Value(0.0)),  # Avoid division by zero
            default=ExpressionWrapper(
                # Ensure floating point division
                F('future_booked_count') * 1.0 / F('total_future_count'),
                output_field=FloatField()
            )
        ),
        # Calculate the final computed rating using the formula
        computed_rating=ExpressionWrapper(
            F('alpha') * F('future_booking_ratio') + (1.0 - F('alpha')) * F('average_estimation'),
            output_field=FloatField()
        )
    ).order_by('computed_rating')  # Sort by the calculated rating in ascending order


def get_lessons_learning_objective():
    if connection.vendor == 'postgresql':
        result = (
            LessonContract.objects
            .values('lesson')  # Группируем по уроку
            .annotate(
                learning=ArrayAgg('learning_objective')  # Собираем learning_objective в массив
            )
            .order_by('lesson')
        )
        return list(result)
    else:  # SQLite, MySQL и другие
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT 
                    lesson, 
                    GROUP_CONCAT(learning_objective) AS learning_list
                FROM LessonContract
                GROUP BY lesson
            """)
            rows = cursor.fetchall()
            return [{'lesson': row[0], 'learning_objective': row[1].split(',')} for row in rows]
