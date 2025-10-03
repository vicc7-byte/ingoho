from django.contrib import admin
from .models import Choice, Question  # Capitalize model names if that's how you defined them

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3

class QuestionAdmin(admin.ModelAdmin):
    # Fields shown in the list view of the admin
    list_display = ["question_text", "pub_date", "was_published_recently"]
    
    # Filters in the sidebar
    list_filter = ["pub_date"]
    
    # Search box fields
    search_fields = ["question_text"]

    # Field grouping in the edit form
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date Information", {"fields": ["pub_date"], "classes": ["collapse"]}),
    ]

    # Inline model
    inlines = [ChoiceInline]

# Register models
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
