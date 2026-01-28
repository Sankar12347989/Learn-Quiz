from django.contrib import admin
from .models import Subject, Quiz, Question, Choice, Attempt, Feedback


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 2

class QuestionInline(admin.StackedInline):
    model = Question
    extra = 1

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title','subject','order')
    list_filter = ('subject',)
    inlines = [QuestionInline]

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('title','slug','created_at')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title','short_description')
    list_filter = ('created_at',)

@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ('user','subject','score','total','completed_at')
    list_filter = ('subject','completed_at')
    search_fields = ('user__username','subject__title')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('email','created_at')
    search_fields = ('email','message')