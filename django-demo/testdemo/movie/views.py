# movie/views.py
from django.http import HttpResponse
from django.shortcuts import render,HttpResponse

def movie_list(request):
    return HttpResponse("电影列表")

def detail(request, movie_id):  # 函数名必须与 urls.py 中引用的一致
    return HttpResponse(f"电影详情: {movie_id}")
