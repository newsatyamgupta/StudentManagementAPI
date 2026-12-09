
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from .models import Student
# from .serializers import StudentSerializer
# from rest_framework.permissions import IsAuthenticated
# from rest_framework.decorators import api_view, permission_classes


# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def student_list(request):
#     students = Student.objects.all()
#     serializer = StudentSerializer(students, many=True)
#     return Response(serializer.data)



# @api_view(['POST'])
# def add_student(request):
#     serializer = StudentSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response({
#             'message': 'Student added successfully',
#             'data': serializer.data
#         })

#     return Response(serializer.errors, status=400)



# @api_view(['PUT'])
# def update_student(request, pk):

#     try:
#         student = Student.objects.get(pk=pk)
#     except Student.DoesNotExist:
#         return Response(
#             {'error': 'Student not found'},
#             status=404
#         )

#     serializer = StudentSerializer(
#         student,
#         data=request.data
#     )

#     if serializer.is_valid():
#         serializer.save()
#         return Response({
#             'message': 'Student updated successfully',
#             'data': serializer.data
#         })

#     return Response(serializer.errors, status=400)



# @api_view(['PATCH'])
# def partial_update_student(request, pk):

#     try:
#         student = Student.objects.get(pk=pk)
#     except Student.DoesNotExist:
#         return Response(
#             {'error': 'Student not found'},
#             status=404
#         )

#     serializer = StudentSerializer(
#         student,
#         data=request.data,
#         partial=True
#     )

#     if serializer.is_valid():
#         serializer.save()
#         return Response({
#             'message': 'Student partially updated',
#             'data': serializer.data
#         })

#     return Response(serializer.errors, status=400)



# @api_view(['DELETE'])
# def delete_student(request, pk):

#     try:
#         student = Student.objects.get(pk=pk)
#     except Student.DoesNotExist:
#         return Response(
#             {'error': 'Student not found'},
#             status=404
#         )

#     student.delete()

#     return Response({
#         'message': 'Student deleted successfully'
#     })

# ------------------------------------------
# from rest_framework import viewsets
# from rest_framework.permissions import IsAuthenticated
# from .models import Student
# from .serializers import StudentSerializer


# class StudentViewSet(viewsets.ModelViewSet):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
#     permission_classes = [IsAuthenticated]

# -------------------------------------------------------------
# searching use huaa h

# from rest_framework import viewsets
# from rest_framework.permissions import IsAuthenticated
# from .models import Student
# from .serializers import StudentSerializer
# from rest_framework import viewsets, filters

# class StudentViewSet(viewsets.ModelViewSet):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
#     permission_classes = [IsAuthenticated]

#     filter_backends = [filters.SearchFilter]
#     search_fields = ['name', 'email', 'course']

# ==============================================================
# filtering use huaa h

from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Student
from .serializers import StudentSerializer
from rest_framework import viewsets, filters

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [
        filters.SearchFilter,
        DjangoFilterBackend
    ]

    search_fields = ['name', 'email', 'course']

    filterset_fields = ['name', 'age', 'course']

# ---------------------------------------------
# ordring filter

filter_backends = [
    filters.SearchFilter,
    DjangoFilterBackend,
    filters.OrderingFilter
]

search_fields = ['name', 'email', 'course']

filterset_fields = ['name', 'age', 'course']

ordering_fields = ['name', 'age', 'course']