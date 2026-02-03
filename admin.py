from django.contrib import admin
from .models import Candidate, Voter

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('cid','name','dept','votes')
    search_fields = ('name','dept')

@admin.register(Voter)
class VoterAdmin(admin.ModelAdmin):
    list_display = ('rollno','name','dept','voted')
    search_fields = ('rollno','name','dept')
