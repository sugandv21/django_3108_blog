from django.urls import path
from django.contrib.auth import views as auth_views
from .views import (
    PostListView, PostDetailView,
    post_create, post_edit, post_delete, home,
    add_comment, delete_comment
)
from .views import register

urlpatterns = [
    path("", home, name="home"), 
    path("posts/", PostListView.as_view(), name="post_list"),
    path("post/new/", post_create, name="post_create"),
    path("post/<slug:slug>/", PostDetailView.as_view(), name="post_detail"),
    path("post/<slug:slug>/edit/", post_edit, name="post_edit"),
    path("post/<slug:slug>/delete/", post_delete, name="post_delete"),

    path("post/<slug:slug>/comment/", add_comment, name="add_comment"),
    path("comment/<int:pk>/delete/", delete_comment, name="delete_comment"),

    path("accounts/login/", auth_views.LoginView.as_view(template_name="blog/layout/login.html"), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(template_name="blog/layout/logged_out.html"), name="logout"),
    path("register/", register, name="register"),
]
