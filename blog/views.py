from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import ListView, DetailView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Post, Comment
from .forms import PostForm, CommentForm

def home(request):
    posts = Post.objects.all().order_by("-created_at")[:5] 
    return render(request, "blog/layout/home.html", {"posts": posts})

# Post list
class PostListView(ListView):
    model = Post
    template_name = "blog/layout/post_list.html"
    context_object_name = "posts"
    paginate_by = 5
    ordering = ["-created_at"]

# Post detail + comments
class PostDetailView(DetailView):
    model = Post
    template_name = "blog/layout/post_detail.html"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comment_form"] = CommentForm()
        return context

@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "Post created successfully!")
            return redirect("post_list")
    else:
        form = PostForm()
    return render(request, "blog/layout/post_form.html", {"form": form})

@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post updated successfully!")
            return redirect("post_detail", slug=post.slug)
    else:
        form = PostForm(instance=post)
    return render(request, "blog/layout/post_form.html", {"form": form})

@login_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)
    if request.method == "POST":
        post.delete()
        messages.success(request, "Post deleted successfully!")
        return redirect("post_list")
    return render(request, "blog/layout/post_confirm_delete.html", {"post": post})

@login_required
def add_comment(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(
                post=post,
                user=request.user,
                text=form.cleaned_data["text"]
            )
            messages.success(request, "Comment added successfully!")
    return redirect("post_detail", slug=slug)

@login_required
def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk, user=request.user)
    post_slug = comment.post.slug
    comment.delete()
    messages.success(request, "Comment deleted successfully!")
    return redirect("post_detail", slug=post_slug)


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully. Please log in.")
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "blog/layout/register.html", {"form": form})