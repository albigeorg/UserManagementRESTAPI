from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

from rest_framework.pagination import PageNumberPagination

from django.shortcuts import get_object_or_404

from .models import Note

from .serializers import NoteSerializer


class NoteListCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = NoteSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(user=request.user)

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    
    def get(self, request):

        notes = Note.objects.filter(user=request.user)

        search = request.query_params.get('search')

        if search:
            notes = notes.filter(
                Q(title__icontains=search) |
                Q(content__icontains=search)
            )

        allowed_fields = [
            'created_at',
            '-created_at',
            'updated_at',
            '-updated_at',
            'title',
            '-title'
        ]

        ordering = request.query_params.get('ordering')

        if ordering in allowed_fields:
            notes = notes.order_by(ordering)
        else:
            notes = notes.order_by('-created_at')

        paginator = PageNumberPagination()
        paginator.page_size = 5

        page = paginator.paginate_queryset(notes, request)

        serializer = NoteSerializer(page, many=True)

        return paginator.get_paginated_response(serializer.data)



class NoteDetailAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, note_id):

        note = get_object_or_404(
            Note,
            id=note_id,
            user=request.user
        )

        serializer = NoteSerializer(note)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    
    def put(self, request, note_id):

        note = get_object_or_404(
            Note,
            id=note_id,
            user=request.user
        )

        serializer = NoteSerializer(
            note,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    
    def patch(self, request, note_id):

        note = get_object_or_404(
            Note,
            id=note_id,
            user=request.user
        )

        serializer = NoteSerializer(
            note,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

        
    def delete(self, request, note_id):

        note = get_object_or_404(
            Note,
            id=note_id,
            user=request.user
        )

        note.delete()

        return Response(
            {"message": "Note deleted successfully."},
            status=status.HTTP_200_OK
        )


