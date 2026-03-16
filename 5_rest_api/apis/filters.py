import django_filters

from apis.models import Student, Teacher


class TeacherFilter(django_filters.FilterSet):
    school = django_filters.NumberFilter(field_name="classrooms__school", distinct=True)

    class Meta:
        model = Teacher
        fields = ["school", "classrooms", "first_name", "last_name", "gender"]


class StudentFilter(django_filters.FilterSet):
    school = django_filters.NumberFilter(field_name="classroom__school")

    class Meta:
        model = Student
        fields = ["school", "classroom", "first_name", "last_name", "gender"]
