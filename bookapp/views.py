from lib2to3.fixes.fix_input import context

from django.shortcuts import render
from .models import Books

# Create your views here.
def home(request):
    books=Books.objects.all()
    context={'books':books}
    return render(request, 'home.html', context)

