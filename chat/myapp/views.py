from django.shortcuts import render
from .models import ChatRoom,ChatMessage
def index(request):
    chat_rooms=ChatRoom.objects.all()
    return render(request,'myapp/index.html',{'chat_rooms':chat_rooms})

def chatroom(request,slug):
    chat_room=ChatRoom.objects.get(slug=slug)
    messages=ChatMessage.objects.filter(room=chat_room)
    return render(request,'myapp/root.html',{'chat_room':chat_room,'messages':messages})
