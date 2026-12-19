from django.core.management.base import BaseCommand
from core.models import Job
class Command(BaseCommand):
    help='Create sample jobs for local development'
    def handle(self,*args,**kwargs):
        samples=[
        ('Junior Python Developer','Example Technologies','Hyderabad','Python, Django, SQL, REST API, Git'),
        ('Frontend Developer Intern','Demo Digital','Remote','JavaScript, React, HTML, CSS, Git'),
        ('Full Stack Developer','Sample Systems','Bengaluru','Python, Django, React, SQL, REST API'),
        ('Graduate Engineer Trainee','Demo Engineering','India','Electrical Engineering, Excel, Communication')]
        for title,company,location,skills in samples:
            Job.objects.get_or_create(title=title,company=company,defaults={'location':location,'skills':skills,'description':'Demo listing for local development. Verify all details with the employer.'})
        self.stdout.write(self.style.SUCCESS('Demo jobs created. These are fictional sample records.'))
