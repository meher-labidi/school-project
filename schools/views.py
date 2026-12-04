from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from .models import School
from .permissions import IsAdminRoleOrReadOnly
from .serializers import SchoolSerializer, SchoolDocumentSerializer

class SchoolViewSet(viewsets.ModelViewSet):
    queryset = School.objects.prefetch_related("documents")
    serializer_class = SchoolSerializer
    permission_classes = [IsAdminRoleOrReadOnly]

    @action(detail=True, methods=["post"], parser_classes=[MultiPartParser, FormParser])
    def upload(self, request, pk=None):
        school = self.get_object()
        serializer = SchoolDocumentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(school=school)
        return Response(serializer.data, status=status.HTTP_201_CREATED)