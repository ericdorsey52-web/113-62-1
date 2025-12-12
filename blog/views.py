from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.urls import reverse
from .models import Post
from .forms import PostForm
from django.db.models import Q


def index(request):
    if request.user.is_authenticated:
        posts = Post.objects.filter(Q(status=Post.STATUS_PUBLISHED) | Q(author=request.user)).distinct()
    else:
        posts = Post.objects.filter(status=Post.STATUS_PUBLISHED)
    return render(request, 'blog/list.html', {'posts': posts})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.status == Post.STATUS_DRAFT and post.author != request.user:
        raise Http404()
    return render(request, 'blog/detail.html', {'post': post})


@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect(post.get_absolute_url())
    else:
        form = PostForm()
    return render(request, 'blog/form.html', {'form': form})


@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        raise Http404()
    if request.method == 'POST':
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect(post.get_absolute_url())
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/form.html', {'form': form, 'post': post})


@login_required
def post_publish(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        raise Http404()
    post.publish()
    return redirect(post.get_absolute_url())
