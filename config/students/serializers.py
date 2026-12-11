
from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student
        fields = '__all__'

    # Field-level validation
    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError(
                "Student age must be at least 18."
            )

        return value

    # Object-level validation
    def validate(self, attrs):
        age = attrs.get('age')
        course = attrs.get('course')

        if course == 'Python Full Stack' and age < 21:
            raise serializers.ValidationError(
                "Python Full Stack requires age 21 or above."
            )

        return attrs
