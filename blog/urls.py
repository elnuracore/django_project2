from . import views
from django.urls import path

urlpatterns = [
    path("first_blog/", views.first_blog),
    path("second_blog/", views.second_blog),
    path("third_blog/", views.third_blog),
    path("", views.blog, name="home_page"),
    path("blog_detail/<int:id>/", views.blog_detail, name = "blog_detail_url"),
    path('search/', views.search_view, name="search")
]
