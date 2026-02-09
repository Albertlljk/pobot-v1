from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import render
from .models import Game
from django.db.models import Q

def game_list(request):
    query = request.GET.get('q') 

    if query:
        games = Game.objects.filter(
            Q(title__icontains=query) | 
            Q(genre__icontains=query) | 
            Q(developer__icontains=query) | 
            Q(publisher__icontains=query)
        )
    else:
        games = Game.objects.all()

    context = {
        'games': games
    }
    return render(request, 'games/game_list.html', context)

def game_detail(request, game_id):
    game = get_object_or_404(Game, pk=game_id)

    context = {
        'game':game,
    }
    return render(request, 'games/game_detail.ht', context)


