from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Conversation, Message
from .serializers import ConversationSerializer, MessageSerializer
from notifications.models import Notification
from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.models import User
from .serializers import CreateConversationSerializer

class ConversationListView(generics.ListCreateAPIView):
    serializer_class = ConversationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(
            participants=self.request.user
        ).order_by('-created_at')


class ConversationDetailView(generics.RetrieveAPIView):
    serializer_class = ConversationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(
            participants=self.request.user
        )


class MessageListCreateView(generics.ListCreateAPIView):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        conversation_id = self.kwargs['conversation_id']

        return Message.objects.filter(
            conversation_id=conversation_id
        ).order_by('created_at')

    def perform_create(self, serializer):
        conversation_id = self.kwargs['conversation_id']

        message = serializer.save(
            sender=self.request.user,
            conversation_id=conversation_id
        )

        conversation = message.conversation

        for user in conversation.participants.exclude(id=self.request.user.id):
            Notification.objects.create(
                user=user,
                title="New message",
                message=f"{self.request.user.username} sent you a message.",
                notification_type="system"
            )

class CreateConversationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = CreateConversationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        other_user = User.objects.get(id=serializer.validated_data['user_id'])

        conversation = Conversation.objects.filter(
            participants=request.user
        ).filter(
            participants=other_user
        ).first()

        if not conversation:
            conversation = Conversation.objects.create()
            conversation.participants.add(request.user, other_user)

        return Response(ConversationSerializer(conversation).data)