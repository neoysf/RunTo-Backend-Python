from django.urls import path
from .views import (
    ConversationListView,
    ConversationDetailView,
    MessageListCreateView,
    CreateConversationView,
)

urlpatterns = [
    path('conversations/', ConversationListView.as_view(), name='conversations'),
    path('conversations/<int:pk>/', ConversationDetailView.as_view(), name='conversation-detail'),
    path('conversations/start/', CreateConversationView.as_view(), name='start-conversation'),
    path(
        'conversations/<int:conversation_id>/messages/',
        MessageListCreateView.as_view(),
        name='messages'
    ),
]