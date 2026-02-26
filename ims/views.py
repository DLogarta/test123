from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')

def submit(request):
    username = request.POST.get('username')
    password = request.POST.get('password')
    if username == "admin" and password == "admin":
        print("Logged hIn!")
    return None