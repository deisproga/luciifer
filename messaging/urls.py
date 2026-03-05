from django.urls import path
from . import views

app_name = 'messaging'

urlpatterns = [
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('inbox/', views.inbox, name='inbox'),
    path('outbox/', views.outbox, name='outbox'),
    path('compose/', views.compose, name='compose'),
    path('compose/<str:recipient_username>/', views.compose, name='compose_to'),
    path('thread/<str:username>/', views.thread_view, name='thread'),
]
