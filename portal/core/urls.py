
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

 
urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    path('subjects/', views.subject_list, name='subjects'),

    path('subjects/<slug:slug>/', views.subject_detail, name='subject_detail'),
    path('subjects/<slug:slug>/quiz/', views.quiz_start, name='quiz_start'),
    path('subjects/<slug:slug>/quiz/submit/', views.quiz_submit, name='quiz_submit'),

    path('certificate/<int:attempt_id>/', views.certificate_view, name='certificate'),
    path('contact/', views.contact_view, name='contact'),
    path('about/', views.about_view, name='about'),

    path('admin-portal/', views.admin_portal, name='admin_portal'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)