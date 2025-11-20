from django.forms import ModelForm
from .models import PetnewsPost

class PetnewsPostForm(ModelForm):
    class Meta:
        model=PetnewsPost
        fields=['category','title','comment','image1','image2']