from django.urls import path
from mehmonxona.views import *

urlpatterns = [
    path('', index, name='home'),
    path('rooms/', room_list, name='room_list'),
    path('add_room/', add_room, name='add_room'),
    path('update_room/<int:pk>/', update_room, name='update_room'),
    path('del_room/<int:pk>/', deal_room_view, name='deal_room_view'),
    path('deal_room/', deal_room_view, name='deal_room_view'),
    path('add_deal/', add_deal, name='add_deal'),
]