from django.shortcuts import render, redirect
from . import models 
from django.contrib import messages
import bcrypt

def index(request):
    if 'log_in' not in request.session:
        request.session['log_in']=False
    return render(request, 'index.html')
def register(request):
    if request.method=="POST":
        errors=models.validate_user(request.POST)
        if len(errors)>0:
            for key, val in errors.items():
                messages.error(request, val)
            return redirect('/')
        else:
            password=request.POST['password']
            hash_pw=bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
            user=models.create_user(request.POST,hash_pw)
            request.session['user']=user
            request.session['user_id'] = user.id
            user_id=user.id
            return redirect('/view_game_page')
    return redirect('/')

def log_in(request):
    if request.method=="POST":
        email=request.POST['email']
        password=request.POST['password']
        user_email=models.log_in(request.POST)
        if user_email:
            logged_user=user_email[0]
            if bcrypt.checkpw(password.encode(),logged_user.password.encode() ):
                request.session['log_in']=True
                request.session['user_id'] = logged_user.id 
                return redirect('/view_game_page')
            else:
                request.session['failed_log_in']="The username or password does'nt match"
                return redirect('/')
        else:
            return redirect('/')
def open_game_page(request):
    user_id=request.session['user_id']
    user=models.get_user(user_id)
    if request.session['log_in']==True:
        context={
            'games':models.get_all_games(),
            'owned_games':models.get_user_games(user_id),
            'user':user,
        }
        return render(request, 'user_dashboard.html', context)
    return redirect('/')
def game_info_editable(request, game_id):
    user_id=request.session.get('user_id')
    user=models.get_user(user_id)
    context={
        'game':models.get_game(game_id),
        'user':user
    }
    return render(request, 'game_info.html', context)
def create_game(request):
    if request.method=='POST':
        errors=models.validate_game(request.POST)
        if len(errors)>0:
            for key, val in errors.items():
                messages.error(request, val)
            return redirect('/view_game_page')
        else:
            user_id=request.session['user_id']
            request.session['game_id']=request.POST['game_id']
            models.create_game(request.POST,user_id)
            return redirect('/view_game_page')
    else:
        return redirect('/view_game_page')

def delete_game(request, game_id):
    models.delete_game(game_id)
    return redirect('/view_game_page') 
def game_info(request, game_id):
    user_id=request.session.get('user_id')
    user=models.get_user(user_id)
    game=models.get_game(game_id)
    context={
        'game':game,
        'user':user
    }
    return render(request, 'edit_game.html', context)
def edit_game(request, game_id):
    if request.method=='POST':
        errors=models.validate_game(request.POST)
        if len(errors)>0:
            for key, val in errors.items():
                messages.error(request, val)
            return redirect('game_info_page', game_id=game_id)
        else:
            user_id=request.session.get('user_id')
            game_id=models.edit_game(request.POST, game_id, user_id)
            return redirect('game_info_page', game_id=game_id)
def view_game(request, game_id):
    user_id=request.session.get('user_id')
    user=models.get_user(user_id)
    game=models.get_game(game_id)
    numbers=range(6)
    context={
        'game':game,
        'user':user,
        'numbers':numbers,
        'favorite_games':models.favorite_games(user_id),
    }
    return render(request, 'game_info_viewer.html', context)
def add_favorite(request, game_id):
    user_id=request.session.get('user_id')
    models.add_favorite(user_id,game_id)
    return redirect('view_game', game_id=game_id)
def rate_game(request, game_id):
    if request.method == 'POST':
        user_id=request.session.get('user_id')
        models.rate_game(user_id, game_id, request.POST)
        return redirect('view_game', game_id=game_id)
        
def log_out(request):
    request.session.clear()
    request.session['log_in']=False
    return redirect('/') 
