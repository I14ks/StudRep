from itertools import product

from django.db.models.signals import post_migrate
from django.dispatch import receiver

@receiver(post_migrate)
def generate_application_forms(sender, **kwargs):
    from django.apps import apps  # Импортируем apps внутри функции

    if sender.name != "app":  # Проверяем, что сигнал срабатывает для нашего приложения
        return

    ApplicationClient = apps.get_model("app", "LessonContract")

    lesson_choices = [choice[0] for choice in ApplicationClient.LESSON_CHOICES]
    learning_choices = [choice[0] for choice in ApplicationClient.LEARNING_CHOICES]

    all_combinations = [
        ApplicationClient(lesson=lesson, learning_objective=learning)
        for lesson, learning in product(lesson_choices, learning_choices)
    ]

    ApplicationClient.objects.bulk_create(all_combinations, ignore_conflicts=True)

