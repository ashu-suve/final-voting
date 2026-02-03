from django.db import models

class Candidate(models.Model):
    cid = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    dept = models.CharField(max_length=10, default="IT")
    votes = models.IntegerField(default=0)

    class Meta:
        db_table = "student_candidate"
class Voter(models.Model):
    rollno = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=100)
    dept = models.CharField(max_length=10, default="IT")
    voted = models.BooleanField(default=False)

    class Meta:
        db_table = "student_voter"

    