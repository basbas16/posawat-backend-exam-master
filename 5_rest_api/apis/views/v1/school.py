from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets

from apis.models import School
from apis.serializers import SchoolDetailSerializer, SchoolSerializer


class SchoolViewSet(viewsets.ModelViewSet):
    queryset = School.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["name"]

    def get_serializer_class(self):
        if self.action == "retrieve":
            return SchoolDetailSerializer
        return SchoolSerializer
