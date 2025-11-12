from django.urls import path
from . import views
urlpatterns = [
   path('', views.index),
   path('reg_form', views.register),
   path('log_in', views.log_in),
   path('view_game_page', views.open_game_page, name='user_dashboard'),
   path('game_info_editable/<int:game_id>', views.game_info_editable, name='game_info_editable'),
   path('create_game', views.create_game, name='create_game'),
   path('game_info_page/<int:game_id>', views.game_info, name='game_info_page'),
   path('delete_game/<int:game_id>', views.delete_game),
   path('edit/<int:game_id>', views.edit_game, name='edit_game'),
   path('view_game/<int:game_id>', views.view_game, name='view_game'),
   path('add_favorite/<int:game_id>', views.add_favorite, name='add_favorite/{{game.id}}'),
   path('log_out', views.log_out),
   path('/rate_game/<int:game_id>', views.rate_game),
]