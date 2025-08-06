from django.urls import path
from . import views


app_name = 'book'


urlpatterns = [

    # path("detail/", views.book_detail_query_string),
    # path("detail/<int:book_id>", views.book_detail_path), 
    # path("detail/slug/<slug:book_id>", views.book_slug),
    path("book_test/<int:book_id>", views.book_test,name="book_test"),
]