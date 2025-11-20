from django.shortcuts import render
from django.views.generic import TemplateView,ListView
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import PetnewsPostForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from .models import PetnewsPost
from django.views.generic import DetailView
from django.views.generic import DeleteView
# Create your views here.

class IndexView(ListView):
    template_name='index.html'
    queryset=PetnewsPost.objects.order_by('-posted_at')
    paginate_by=9
    
@method_decorator(login_required, name='dispatch')
class CreatePetnewsView(CreateView):
    form_class=PetnewsPostForm
    template_name="post_petnews.html"
    success_url=reverse_lazy('petnews:post_done')
    def form_valid(self, form):
        postdata=form.save(commit=False)
        postdata.user=self.request.user
        postdata.save()
        return super().form_valid(form)
    
class PostSuccessView(TemplateView):
    template_name='post_success.html'

class CategoryView(ListView):
    template_name='index.html'
    paginate_by=9
    def get_queryset(self):
        category_id=self.kwargs['category']
        categories=PetnewsPost.objects.filter(category=category_id).order_by('-posted_at')
        return categories
    
class UserView(ListView):
    template_name='index.html'
    paginate_by=9
    def get_queryset(self):
        user_id=self.kwargs['user']
        user_list=PetnewsPost.objects.filter(user=user_id).order_by('-posted_at')
        return user_list
    
class DetailView(DetailView):
    template_name='detail.html'
    model=PetnewsPost

class MypageView(ListView):
    template_name='mypage.html'
    paginate_by=9
    def get_queryset(self):
        queryset=PetnewsPost.objects.filter(user=self.request.user).order_by('-posted_at')
        return queryset
    
class PetnewsDeleteView(DeleteView):
    model=PetnewsPost
    template_name='photo_delete.html'
    success_url=reverse_lazy('petnews:mypage')
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)