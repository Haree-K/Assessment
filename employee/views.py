# from django.shortcuts import render,redirect
# from django.http import HttpResponse
# # Create your views here.
# def home(request):
#     return render(request, 'index.html')

# def admin(request):
#     return HttpResponse("Hello, welcome to the Admin Management System!")

# def alterpage(request):
#     return redirect(admin)


from django.shortcuts import render, redirect
from django.http import HttpResponse

def home(request):
    return render(request, 'index.html')

def admin(request):
    return HttpResponse("Hello, welcome to the Admin Management System!")

def alterpage(request):
    return redirect('admin_page')

def blog(request):
    return render(request, 'blog.html')
    
def post_page(request, post_id):
    return render(request, 'post.html', {'post_id': post_id})