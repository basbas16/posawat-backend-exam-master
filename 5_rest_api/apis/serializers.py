from rest_framework import serializers

from .models import Classroom, School, Student, Teacher


class StrictSerializerMixin:
    def to_internal_value(self, data):
        # 1. Get the set of expected fields
        expected_fields = set(self.fields.keys())
        # 2. Get the set of received fields
        received_fields = set(data.keys())
        # 3. Identify unexpected fields
        unexpected_fields = received_fields - expected_fields
        if unexpected_fields:
            raise serializers.ValidationError(
                {field: "This field is not expected." for field in unexpected_fields}
            )
        return super().to_internal_value(data)


class StudentSerializer(StrictSerializerMixin, serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"


class TeacherSerializer(StrictSerializerMixin, serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = "__all__"


class ClassroomSerializer(StrictSerializerMixin, serializers.ModelSerializer):
    class Meta:
        model = Classroom
        fields = "__all__"


class ClassroomDetailSerializer(serializers.ModelSerializer):
    teachers = TeacherSerializer(many=True, read_only=True)
    students = StudentSerializer(many=True, read_only=True)

    class Meta:
        model = Classroom
        fields = ["id", "school", "year", "section", "teachers", "students"]


class TeacherDetailSerializer(serializers.ModelSerializer):
    classrooms = ClassroomSerializer(many=True, read_only=True)

    class Meta:
        model = Teacher
        fields = ["id", "first_name", "last_name", "gender", "classrooms"]


class StudentDetailSerializer(serializers.ModelSerializer):
    classroom = ClassroomSerializer(read_only=True)

    class Meta:
        model = Student
        fields = ["id", "first_name", "last_name", "gender", "classroom"]


class SchoolSerializer(StrictSerializerMixin, serializers.ModelSerializer):
    class Meta:
        model = School
        fields = "__all__"


class SchoolDetailSerializer(serializers.ModelSerializer):
    classroom_count = serializers.SerializerMethodField()
    teacher_count = serializers.SerializerMethodField()
    student_count = serializers.SerializerMethodField()

    class Meta:
        model = School
        fields = [
            "id",
            "name",
            "abbreviation",
            "address",
            "classroom_count",
            "teacher_count",
            "student_count",
        ]

    def get_classroom_count(self, obj):
        return obj.classrooms.count()

    def get_teacher_count(self, obj):
        return Teacher.objects.filter(classrooms__school=obj).distinct().count()

    def get_student_count(self, obj):
        return Student.objects.filter(classroom__school=obj).count()
