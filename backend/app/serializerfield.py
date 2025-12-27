import phonenumbers
from rest_framework import serializers


class PhoneNumberField(serializers.CharField):
    def to_internal_value(self, value):
        # Убираем лишние пробелы
        value = super().to_internal_value(value).strip()
        try:
            # Проверяем номер телефона с помощью phonenumbers
            phone_number = phonenumbers.parse(value, None)  # Укажите 'RU' или другой код страны по умолчанию
            if not phonenumbers.is_valid_number(phone_number):
                raise serializers.ValidationError("Неверный номер телефона.")
        except phonenumbers.NumberParseException:
            raise serializers.ValidationError("Неверный формат номера телефона.")

        # Возвращаем нормализованный номер телефона (например, в международном формате)
        return phonenumbers.format_number(phone_number, phonenumbers.PhoneNumberFormat.E164)
