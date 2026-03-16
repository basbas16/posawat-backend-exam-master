from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets

from apis.models import Classroom
from apis.serializers import ClassroomDetailSerializer, ClassroomSerializer


class ClassroomViewSet(viewsets.ModelViewSet):
    queryset = Classroom.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["school", "year"]

    def get_serializer_class(self):
        if self.action == "retrieve":
            return ClassroomDetailSerializer
        return ClassroomSerializer
