from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm 
from django.contrib.auth import login, authenticate
from django.contrib import messages
from .models import Course, Enrollment, ContactMessage

# Home Page
def home(request):
    courses = Course.objects.all()[:3] 
    return render(request, 'The_Online_Ostad/home.html', {'courses': courses})

# Courses Page
def courses(request):
    all_courses = Course.objects.all() 
    return render(request, 'The_Online_Ostad/courses.html', {'courses': all_courses})

# Registration Logic
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully!')
            return redirect('login') 
    else:
        form = UserCreationForm()
    return render(request, 'The_Online_Ostad/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
 
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user) 
                return redirect('home') 
    else:
        form = AuthenticationForm()
    return render(request, 'The_Online_Ostad/login.html', {'form': form})

# Other Pages
def teachers(request):
    return render(request, 'The_Online_Ostad/teachers.html')

def about(request):
    return render(request, 'The_Online_Ostad/about.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        message = request.POST.get('message')

        ContactMessage.objects.create(name=name, message=message)
        messages.success(request, "Message sent successfully! We will contact you soon.")
        return redirect('contact')
        
    return render(request, 'The_Online_Ostad/contact.html')



def enroll_course(request, course_id):
    if request.user.is_authenticated:
        course = Course.objects.get(id=course_id)
    
        already_enrolled = Enrollment.objects.filter(student=request.user, course=course).exists()
        
        if not already_enrolled:
            Enrollment.objects.create(student=request.user, course=course)
            messages.success(request, f"Successfully enrolled in {course.name}!")
        else:
            messages.warning(request, "You are already enrolled in this course.")
        
        return redirect('courses')
    else:
        messages.error(request, "Please login to enroll.")
        return redirect('login')