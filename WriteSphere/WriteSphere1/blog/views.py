from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Post, Category, Tag

def home(request):
    posts = Post.objects.filter(is_published=True).order_by('-created_at')
    categories = Category.objects.all()
    context = {
        'posts': posts,
        'categories': categories,
    }
    return render(request, 'blog/home.html', context)

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    return render(request, 'blog/post_detail.html', {'post': post})

@login_required
def dashboard(request):
    posts = request.user.posts.all().order_by('-created_at')
    return render(request, 'blog/dashboard.html', {'posts': posts})

@login_required
def create_post(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        tags_raw = request.POST.get('tags')
        cover_image = request.FILES.get('cover_image')
        action = request.POST.get('action') # 'draft' or 'publish'
        
        # Simple slug generation
        from django.utils.text import slugify
        import uuid
        base_slug = slugify(title)
        slug = f"{base_slug}-{uuid.uuid4().hex[:6]}"
        
        category = Category.objects.filter(id=category_id).first() if category_id else None
        
        post = Post(
            title=title,
            slug=slug,
            author=request.user,
            content=content,
            category=category,
            is_published=(action == 'publish')
        )
        if cover_image:
            post.cover_image = cover_image
        post.save()
        
        if tags_raw:
            tag_names = [t.strip() for t in tags_raw.split(',') if t.strip()]
            for tk in tag_names:
                tag_obj, _ = Tag.objects.get_or_create(
                    name=tk, 
                    defaults={'slug': slugify(tk)}
                )
                post.tags.add(tag_obj)
        
        from django.contrib import messages
        messages.success(request, 'Post successfully saved!')
        return redirect('dashboard')
        
    categories = Category.objects.all()
    return render(request, 'blog/create_post.html', {'categories': categories})

def setup_sample_data(request):
    from django.http import HttpResponse
    from accounts.models import User
    # Create sample user, category, and posts for testing the UI
    if not User.objects.filter(username='demo').exists():
        user = User.objects.create_superuser('demo', 'demo@example.com', 'demo')
        cat, _ = Category.objects.get_or_create(name='Technology', slug='technology')
        Post.objects.create(
            title='The Future of AI in Web Development',
            slug='future-ai-web-dev',
            author=user,
            content='Artificial intelligence is revolutionizing the way we build web applications...',
            category=cat,
            is_published=True
        )
        Post.objects.create(
            title='10 Tailwind CSS Tricks',
            slug='10-tailwind-css-tricks',
            author=user,
            content='Tailwind CSS makes styling easy. Here are some advanced tricks...',
            category=cat,
            is_published=True
        )
    return HttpResponse("Sample data created!")
