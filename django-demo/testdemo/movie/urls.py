# movie/urls.py
from django.urls import path
from . import views

app_name = 'movie'

urlpatterns = [
    path('list/', views.movie_list, name='movie_list'),
    path('detail/<int:movie_id>/', views.detail, name='movie-detail'),  # 修改这里

]