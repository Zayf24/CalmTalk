from django.shortcuts import render, get_object_or_404
# from django.http import HttpResponse
from .forms import *
# from django.contrib.auth.hashers import make_password
from django.contrib import messages
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def blog_detail(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    
    if request.method == 'POST':
        if request.user.is_authenticated:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.author = request.user
                comment.post = post
                comment.save()
                messages.success(request, "Comment added!")
                return redirect('blog_detail', post_id=post.id)
            else:
                messages.error(request, "There was an error with your comment. Please try again.")
        else:
            messages.error(request, "You must be logged in to comment.")
            return redirect('login')
    else:
        form = CommentForm() if request.user.is_authenticated else None

    return render(request, 'blog/blog_detail.html', {'post': post, 'comment_form': form})

def delete_blog(request,post_id):
    if request.method == 'POST':
        # post_id = request.POST.get('post_id')
        post = BlogPost.objects.filter(id=post_id)
        post.delete()
        messages.success(request, "Post deleted successfully!")
        return redirect('profile')
    return redirect('profile')
