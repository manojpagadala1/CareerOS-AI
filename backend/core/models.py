from django.db import models

class Job(models.Model):
    title=models.CharField(max_length=180)
    company=models.CharField(max_length=180)
    location=models.CharField(max_length=180,blank=True)
    job_type=models.CharField(max_length=50,default='Full-time')
    experience=models.CharField(max_length=100,blank=True)
    skills=models.TextField(blank=True,help_text='Comma-separated skills')
    description=models.TextField(blank=True)
    source_url=models.URLField(blank=True)
    deadline=models.DateField(null=True,blank=True)
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'{self.title} — {self.company}'

class ResumeAnalysis(models.Model):
    filename=models.CharField(max_length=255)
    extracted_text=models.TextField(blank=True)
    skills=models.JSONField(default=list)
    score=models.PositiveSmallIntegerField(default=0)
    summary=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)

class Application(models.Model):
    STATUS=[('saved','Saved'),('applied','Applied'),('screening','Screening'),('interview','Interview'),('offer','Offer'),('rejected','Rejected')]
    job=models.ForeignKey(Job,on_delete=models.CASCADE,related_name='applications',null=True,blank=True)
    company=models.CharField(max_length=180)
    role=models.CharField(max_length=180)
    status=models.CharField(max_length=20,choices=STATUS,default='saved')
    notes=models.TextField(blank=True)
    applied_on=models.DateField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'{self.role} at {self.company}'
