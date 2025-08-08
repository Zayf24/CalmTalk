from django.shortcuts import render, get_object_or_404
from .models import Room, Message
from django.contrib.auth.decorators import login_required

@login_required
def chat_room(request, room_name):
    room = get_object_or_404(Room, name=room_name)
    messages = Message.objects.filter(room=room).order_by('timestamp')[:30]
    return render(request, 'chats/room.html', {
        'room_name': room_name,
        'messages': messages
    })