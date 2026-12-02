from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Note


class NoteAPITestCase(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='testuser',
            password='TestPassword123!'
        )

        self.other_user = User.objects.create_user(
            username='otheruser',
            password='TestPassword123!'
        )

        self.token = str(RefreshToken.for_user(self.user).access_token)

        self.client.credentials(
            HTTP_AUTHORIZATION=f'Bearer {self.token}'
        )

        self.note = Note.objects.create(
            user=self.user,
            title='Test Note',
            content='Testing Django REST Framework'
        )

    def test_create_note(self):

        data = {
            'title': 'New Note',
            'content': 'This is a test note'
        }

        response = self.client.post(
            '/api/notes/',
            data,
            format='json'
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Note.objects.count(), 2)

    def test_list_notes(self):

        response = self.client.get('/api/notes/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)

    def test_retrieve_note(self):

        response = self.client.get(
            f'/api/notes/{self.note.id}/'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_update_note(self):

        data = {'title': 'Updated Note'}

        response = self.client.patch(
            f'/api/notes/{self.note.id}/',
            data,
            format='json'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.note.refresh_from_db()

        self.assertEqual(self.note.title, 'Updated Note')

    def test_delete_note(self):

        response = self.client.delete(
            f'/api/notes/{self.note.id}/'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertFalse(Note.objects.filter(id=self.note.id).exists())

    def test_user_cannot_access_other_users_note(self):

        other_note = Note.objects.create(
            user=self.other_user,
            title='Private Note',
            content='This belongs to another user'
        )

        response = self.client.get(
            f'/api/notes/{other_note.id}/'
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
