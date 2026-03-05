from django.db.models import Count
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Message
from .forms import ComposeForm
from django.db import models

User = get_user_model()

@login_required
def leaderboard(request):
    leaderboard_data = (
        User.objects
        .annotate(score=Count('task'))
        .order_by('-score')
    )
    return render(request, 'messaging/leaderboard.html', {
        'leaderboard': leaderboard_data
    })

@login_required
def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    sins = []
    return render(request, 'messaging/profile.html', {'profile_user': user, 'sins': sins})

@login_required
def inbox(request):
    messages = Message.objects.filter(recipient=request.user).order_by('-created_at')
    return render(request, 'messaging/inbox.html', {'messages': messages})

@login_required
def outbox(request):
    messages = Message.objects.filter(sender=request.user).order_by('-created_at')
    return render(request, 'messaging/outbox.html', {'messages': messages})

@login_required
def thread_view(request, username):
    other = get_object_or_404(User, username=username)
    qs = Message.objects.filter(
        (models.Q(sender=request.user) & models.Q(recipient=other)) |
        (models.Q(sender=other) & models.Q(recipient=request.user))
    ).order_by('created_at')
    Message.objects.filter(sender=other, recipient=request.user, is_read=False).update(is_read=True)
    form = ComposeForm(initial={'recipient': other})
    if request.method == 'POST':
        form = ComposeForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.sender = request.user
            msg.save()
            return redirect(reverse('messaging:thread', args=[other.username]))
    return render(request, 'messaging/thread.html', {'other': other, 'messages': qs, 'form': form})

@login_required
def compose(request, recipient_username=None):
    initial = {}
    if recipient_username:
        recipient = get_object_or_404(User, username=recipient_username)
        initial['recipient'] = recipient
    if request.method == 'POST':
        form = ComposeForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.sender = request.user
            msg.save()
            return redirect('messaging:outbox')
    else:
        form = ComposeForm(initial=initial)
    return render(request, 'messaging/compose.html', {'form': form})

