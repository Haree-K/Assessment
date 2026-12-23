from django.shortcuts import render

# Create your views here.
def  viewpost(request):
    return render(request,'blog.html')