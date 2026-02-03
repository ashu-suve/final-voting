from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Candidate, Voter
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
import csv

# Home page - shows simple UI with voter input
def home(request):
    return render(request, "home.html")

# Admin-only add candidate (also available in Django admin)
@login_required
def add_candidate(request):
    if request.method == "POST":
        name = request.POST.get("name").strip()
        dept = request.POST.get("dept").strip().upper()
        if Candidate.objects.filter(name__iexact=name, dept=dept).exists():
            messages.error(request, f"Candidate '{name}' already exists in {dept}.")
            return redirect('add_candidate')
        Candidate.objects.create(name=name, dept=dept)
        messages.success(request, f"Candidate '{name}' added.")
        return redirect('add_candidate')
    return render(request, "add_candidate.html")

# Admin-only add voter
@login_required
def add_voter(request):
    if request.method == "POST":
        rollno = request.POST.get("rollno").strip().upper()
        name = request.POST.get("name").strip()
        dept = request.POST.get("dept").strip().upper()
        if Voter.objects.filter(rollno=rollno).exists():
            messages.error(request, f"Voter {rollno} already exists.")
            return redirect('add_voter')
        Voter.objects.create(rollno=rollno, name=name, dept=dept)
        messages.success(request, f"Voter {rollno} added.")
        return redirect('add_voter')
    return render(request, "add_voter.html")

# Student voting page — enter ?voter=ROLL or form submits GET -> /vote/
def vote_page(request):
    voter_roll = request.GET.get("voter")
    if not voter_roll:
        return render(request, "vote_enter.html")

    voter_roll = voter_roll.strip().upper()
    try:
        voter = Voter.objects.get(rollno=voter_roll)
    except Voter.DoesNotExist:
        return render(request, "vote_error.html", {"message": "Voter not registered. Please contact admin."})

    if voter.voted:
        return render(request, "vote_error.html", {"message": "You have already voted!"})

    candidates = Candidate.objects.filter(dept=voter.dept)
    if not candidates.exists():
        return render(request, "vote_error.html", {"message": f"No candidates available for department {voter.dept}."})

    return render(request, "vote.html", {"voter": voter, "candidates": candidates})

# Cast vote
def cast_vote(request, cid, voter_roll):
    voter_roll = voter_roll.strip().upper()
    try:
        voter = Voter.objects.get(rollno=voter_roll)
        candidate = Candidate.objects.get(cid=cid)
    except (Voter.DoesNotExist, Candidate.DoesNotExist):
        return render(request, "vote_error.html", {"message": "Invalid voter or candidate."})

    if voter.voted:
        return render(request, "vote_error.html", {"message": "You already voted!"})

    if voter.dept != candidate.dept:
        return render(request, "vote_error.html", {"message": "Cannot vote for another department candidate!"})

    candidate.votes += 1
    candidate.save()

    voter.voted = True
    voter.save()

    return render(request, "success.html", {"message": f"Thank you {voter.name}, your vote has been recorded."})

def admin_dashboard(request):
    total_voters = Voter.objects.count()
    voted = Voter.objects.filter(voted=True).count()
    remaining = total_voters - voted
    candidates = Candidate.objects.all().order_by('-votes')
    return render(request, "admin_dashboard.html", {
        "total_voters": total_voters,
        "voted": voted,
        "remaining": remaining,
        "candidates": candidates
    })
def vote_page(request):
    voter_roll = request.GET.get('voter')
    if not voter_roll:
        messages.error(request, "Voting Error: Please provide your Roll Number using ?voter=ROLLNO")
        return render(request, 'vote_page.html')

    try:
        voter = Voter.objects.get(rollno=voter_roll)
        if voter.voted:
            messages.warning(request, "You have already voted!")
            return render(request, 'vote_page.html')
    except Voter.DoesNotExist:
        messages.error(request, "Voter not registered. Please contact admin.")
        return render(request, 'vote_page.html')

    # Only candidates from the same department
    candidates = Candidate.objects.filter(dept=voter.dept)
    return render(request, 'vote_page.html', {'candidates': candidates, 'voter': voter})


def cast_vote(request, cid, voter_roll):
    try:
        voter = Voter.objects.get(rollno=voter_roll)
        candidate = Candidate.objects.get(cid=cid)
        if voter.voted:
            messages.warning(request, "You have already voted!")
        elif candidate.dept != voter.dept:
            messages.error(request, "You cannot vote for another department candidate!")
        else:
            candidate.votes += 1
            candidate.save()
            voter.voted = True
            voter.save()
            messages.success(request, f"Vote recorded for {candidate.name}")
    except Voter.DoesNotExist:
        messages.error(request, "Voter not registered!")
    except Candidate.DoesNotExist:
        messages.error(request, "Candidate not found!")

    return redirect(f'/vote/?voter={voter_roll}')


def results(request):
    candidates = Candidate.objects.all()
    return render(request, 'results.html', {'candidates': candidates})
