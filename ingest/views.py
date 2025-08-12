from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import Agent, SystemSnapshot
from rest_framework_simplejwt.authentication import JWTAuthentication

# Create your views here.

class SystemSnapshotIngestView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        agent_id = request.data.get('agent_id')
        snapshot_data = request.data.get('snapshot_data')
        if not agent_id or not snapshot_data:
            return Response({'error': 'agent_id and snapshot_data are required.'}, status=status.HTTP_400_BAD_REQUEST)
        agent, created = Agent.objects.get_or_create(agent_id=agent_id)
        snapshot = SystemSnapshot.objects.create(agent=agent, data=snapshot_data)
        return Response({'message': 'Snapshot ingested successfully.', 'snapshot_id': snapshot.id}, status=status.HTTP_201_CREATED)
