from django.db import models

# Create your models here.
import re 
from datetime import date

class UserManager(models.Manager):
    def validate_user_sign_up(self, post_data):
        errors={}
        email_regex=re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
        first_name=post_data['first_name'].strip()
        last_name=post_data['last_name'].strip()
        email=post_data['email']
        password=post_data['password']

        if len(first_name)<4:
            errors['first_name1_error']='The First Name should be at least 2 characters.'
        if len(last_name)<4:
            errors['last_name1_error']='The Last Name should be at least 2 characters.'
        if not(email_regex.match(email)):
            errors['email1_error']='Invalid Email'
        if check_email_existance(email):
            errors['email2_error']='Invalid Email or Password'
        if len(password)<8:
            errors['password1_error']='The password should be at least 8 characters.'
        if password != post_data['confirm_password']:
            errors['password2_error']="The password and confirm password does'nt match"
        if post_data['birth_date']:
            birth_date=date.fromisoformat(post_data['birth_date'])
        if birth_date>date.today():
            errors['birth_date_error']= "The Birthdate should be before today date."
        else:
            today=date.today()
            age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
            if age < 18:
                errors['birth_date_error']= "You must be at least 13 years to register."
        return errors
class GameManager(models.Manager):
    def validate_game(self, post_data):
        name=post_data['game_name']
        desc=post_data['desc']
        errors={}
        if len(name)<2:
            errors['name_error']='The name should be at least 2 characters'
        if len(desc)<1:
            errors['desc_error']="The name should'nt be Empty! "
        if post_data['release_date']:
            release_date=date.fromisoformat(post_data['release_date'])
            if release_date>date.today():
                errors['release_date_error']="Release Date is invalid"
        return errors
class User(models.Model):
    first_name=models.CharField(max_length=255)
    last_name=models.CharField(max_length=255)
    email=models.CharField(max_length=255)
    password=models.CharField(max_length=255)
    birth_date=models.DateField()
    created_at=models.DateTimeField(auto_now_add=True)
    updtaed_at=models.DateTimeField(auto_now=True)
    objects=UserManager()
class Game(models.Model):
    name=models.CharField(max_length=255)
    gener=models.CharField(max_length=255)
    release_date=models.DateField()
    desc=models.TextField(max_length=255)
    created_at=models.DateTimeField(auto_now_add=True)
    updtaed_at=models.DateTimeField(auto_now=True)
    created_by=models.ForeignKey(User, related_name='created_game', on_delete=models.CASCADE)
    user=models.ManyToManyField(User, related_name='favorite_games')
    objects=GameManager()
class Rating(models.Model):
    user=models.ForeignKey(User, related_name='user_rating', on_delete=models.CASCADE)
    game=models.ForeignKey(User, related_name='game_rating', on_delete=models.CASCADE)
    rate=models.IntegerField()
    created_at=models.DateTimeField(auto_now_add=True)
    updtaed_at=models.DateTimeField(auto_now=True) 

def validate_user(post_date):
    return User.objects.validate_user_sign_up(post_date)
def validate_game(post_data):
    return Game.objects.validate_game(post_data)
def log_in(post_data):
    email=post_data['email']
    password=post_data['password']
    return User.objects.filter(email=email)
def check_email_existance(email):
    return User.objects.filter(email=email).exists()
def create_user(post_data, hash_pw):
    first_name=post_data['first_name']
    last_name=post_data['last_name']
    email=post_data['email']
    birth_date=post_data['birth_date']
    return User.objects.create(first_name=first_name,last_name=last_name,email=email, password=hash_pw , birth_date=birth_date)


def get_user(user_id):
    return User.objects.get(id=user_id)
def get_game(game_id):
    return Game.objects.get(id=game_id)
def get_all_games():
    return Game.objects.all()
def get_user_games(user_id):
    user=User.objects.get(id=user_id)
    return user.created_game.all()

def create_game(post_data, user_id):
    user=get_user(user_id)
    name=post_data['game_name']
    gener=post_data['gener']
    release_date=post_data['release_date']
    desc=post_data['desc']
    return Game.objects.create(name=name, gener=gener, release_date=release_date, desc=desc, created_by=user )
def delete_game(game_id):
    game=Game.objects.get(id=game_id)
    return game.delete()
def edit_game(post_data, game_id, user_id):
    user=get_user(user_id)
    game=get_game(game_id)
    game.name=post_data['game_name']
    game.gener=post_data['gener']
    game.release_date=post_data['release_date']
    game.desc=post_data['desc']
    game.save()
    return game.id

def add_favorite(user_id, game_id):
    user=get_user(user_id)
    game=get_game(game_id)
    return user.favorite_games.add(game)
def favorite_games(user_id):
    user=get_user(user_id)
    return user.favorite_games.all()
def rate_game(user_id, game_id, post_data):
    rate=int(post_data['rate'])
    user=get_user(user_id)
    game=get_game(game_id)
    return Rating.objects.create(rate=rate, user=user, game=game)
