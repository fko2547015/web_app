# from django.views.generic import ListView
from django.shortcuts import render
# from .models import BlogPost
from django.views.generic import ListView, DetailView
from .models import BlogPost

# Create your views here.
class IndexView(ListView):
    template_name = 'blogapp/index.html'
    context_object_name = 'orderby_records'
    queryset = BlogPost.objects.order_by('-posted_at')
    paginate_by = 4

class BlogDetail(DetailView):
    template_name = 'blogapp/post.html'
    model = BlogPost

class ScienceView(ListView):
    template_name ='blogapp/science_list.html'
    model = BlogPost
    context_object_name = 'science_records'
    queryset = BlogPost.objects.filter(category='science').order_by('-posted_at')
    paginate_by = 2

class DailylifeView(ListView):
    template_name ='blogapp/dailylife_list.html'
    model = BlogPost
    context_object_name = 'dailylife_records'
    queryset = BlogPost.objects.filter(category='dailylife').order_by('-posted_at')
    paginate_by = 2

class MusicView(ListView):
    template_name ='blogapp/music_list.html'
    model = BlogPost
    context_object_name = 'music_records'
    queryset = BlogPost.objects.filter(category='music').order_by('-posted_at')
    paginate_by = 2