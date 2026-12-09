
from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student
        fields = '__all__'

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Name cannot be empty"
            )
        return value

    def validate_age(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Age must be greater than zero"
            )
        return value
