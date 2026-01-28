from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify
from .models import Subject, Quiz, Question, Choice, Attempt, Feedback
from .forms import SignupForm, FeedbackForm

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = SignupForm()
    return render(request, 'core/signup.html', {'form': form})

def contact_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact')
    else:
        form = FeedbackForm()
    return render(request, 'core/contact.html', {'form': form})

def home(request):
    subjects = Subject.objects.all()
    latest_attempt = None
    if request.user.is_authenticated:
        latest_attempt = Attempt.objects.filter(user=request.user).first()
    
    # Additional quiz-related details
    total_subjects = subjects.count()
    total_quizzes = Quiz.objects.count()
    total_users = User.objects.count()
    if request.user.is_authenticated:
        recent_attempts = Attempt.objects.filter(user=request.user).select_related('user', 'subject').order_by('-completed_at')[:5]
    else:
        recent_attempts = Attempt.objects.none()  # No recent attempts for non-authenticated users
    total_attempts = Attempt.objects.count()
    first_quiz = Quiz.objects.order_by('subject__title', 'order').first()
    
    context = {
        'subjects': subjects,
        'latest_attempt': latest_attempt,
        'total_subjects': total_subjects,
        'total_quizzes': total_quizzes,
        'total_users': total_users,
        'recent_attempts': recent_attempts,
        'total_attempts': total_attempts,
        'first_quiz': first_quiz,
        'hide_navbar': False,
    }
    return render(request, 'core/home.html', context)

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email','').strip().lower()
        password = request.POST.get('password','')
        # simple auth model: username will be email
        user = authenticate(request, username=email, password=password)
        if user:
            login(request, user)
            messages.success(request, 'Logged in successfully.')
            return redirect('home')
        messages.error(request, 'Invalid email or password.')
    return render(request, 'core/login.html')

def signup_view(request):
    if request.method == 'POST':
        email = request.POST.get('email','').strip().lower()
        password = request.POST.get('password','')
        if not email or not password:
            messages.error(request, 'Email and password are required.')
            return render(request, 'core/signup.html')
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Account already exists. Please login.')
            return redirect('login')
        user = User.objects.create_user(username=email, email=email, password=password)
        login(request, user)
        messages.success(request, 'Welcome! Account created.')
        return redirect('home')
    return render(request, 'core/signup.html')

def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')

def subject_list(request):
    """Render a simple subjects index page."""
    subjects = Subject.objects.all()
    return render(request, 'core/subjects.html', {'subjects': subjects})


def subject_detail(request, slug):
    subject = get_object_or_404(Subject, slug=slug)
    return render(request, 'core/subject_detail.html', {'subject': subject})

@login_required
def quiz_start(request, slug):
    subject = get_object_or_404(Subject, slug=slug)
    quiz = subject.quizzes.order_by('order').first()
    questions = quiz.questions.prefetch_related('choices') if quiz else []
    return render(request, 'core/quiz.html', {'subject': subject, 'quiz': quiz, 'questions': questions})

@login_required
def quiz_submit(request, slug):
    subject = get_object_or_404(Subject, slug=slug)
    quiz = subject.quizzes.order_by('order').first()
    if request.method != 'POST' or not quiz:
        messages.error(request, 'Invalid quiz submission.')
        return redirect('quiz_start', slug=slug)

    questions = quiz.questions.all()
    total = questions.count()
    score = 0
    for q in questions:
        choice_id = request.POST.get(f'question_{q.id}')
        if choice_id:
            try:
                choice = Choice.objects.get(id=int(choice_id), question=q)
                if choice.is_correct:
                    score += 1
            except Choice.DoesNotExist:
                pass
    attempt = Attempt.objects.create(user=request.user, subject=subject, score=score, total=total)
    messages.success(request, f'You scored {score}/{total}.')
    return redirect('certificate', attempt_id=attempt.id)

def certificate_view(request, attempt_id):
    attempt = get_object_or_404(Attempt, id=attempt_id)
    return render(request, 'core/certificate.html', {'attempt': attempt})

def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name','')
        email = request.POST.get('email','')
        message = request.POST.get('message','')
        if name and email and message:
            Feedback.objects.create(name=name, email=email, message=message)
            messages.success(request, 'Thanks for your feedback!')
            return redirect('contact')
        messages.error(request, 'Please fill all fields.')
    return render(request, 'core/contact.html')

def about_view(request):
    return render(request, 'core/about.html')

def is_admin(user):
    return user.is_superuser

@user_passes_test(is_admin)
def admin_portal(request):
    subjects = Subject.objects.all()
    feedbacks = Feedback.objects.all()
    users = User.objects.all()
    return render(request, 'core/admin_portal.html', {'subjects': subjects, 'feedbacks': feedbacks, 'users': users})