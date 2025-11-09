from django.shortcuts import render, redirect
from .models import *
from .forms import UserForm,LoginForm,IdeaForm

def home(request):
    h="harsha vardhan"
    return render(request,'main.html',{"h":h})

def register(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')  # Replace 'success' with your actual success URL name
            
    else:
        form = UserForm()
    return render(request, 'register.html', {'form': form})

def login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            uname = form.cleaned_data['username']
            pwd = form.cleaned_data['password']
            try:
                user = Cuser.objects.get(username=uname, password=pwd)
                request.session['user_id'] = user.id
                request.session['user_name'] = user.username
                return redirect('home')  # or 'dashboard' or 'home'
            except Cuser.DoesNotExist:
                form.add_error(None, 'Invalid username or password')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})


def home(request):
    user_id = request.session.get('user_id')
    liked_ideas = []

    if user_id:
        liked_ideas = Like.objects.filter(uname_id=user_id).values_list('iname_id', flat=True)

    if request.method == 'POST':
        form = IdeaForm(request.POST)
        if form.is_valid():
            idea = form.save(commit=False)
            if user_id:
                try:
                    user = Cuser.objects.get(id=user_id)
                    idea.uname = user
                    idea.save()
                    return redirect('home')
                except Cuser.DoesNotExist:
                    form.add_error(None, "Logged-in user not found. Please login again.")
            else:
                form.add_error(None, "Session expired or user not logged in.")
    else:
        form = IdeaForm()

    h = Idea.objects.all()

    return render(request, 'home.html', {
        'form': form,
        'h': h,
        'liked_ideas': liked_ideas
    })

def like(request,id=None):
    pass