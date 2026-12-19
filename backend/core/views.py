from rest_framework.decorators import api_view, parser_classes
from rest_framework.response import Response
from rest_framework import status, viewsets
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.db.models import Count
from .models import Job, ResumeAnalysis, Application
from .serializers import JobSerializer, ApplicationSerializer
from .ai import score_resume, ask_ai

class JobViewSet(viewsets.ModelViewSet):
    queryset=Job.objects.filter(is_active=True).order_by('-created_at')
    serializer_class=JobSerializer
    def get_queryset(self):
        qs=super().get_queryset()
        q=self.request.query_params.get('q')
        location=self.request.query_params.get('location')
        if q: qs=qs.filter(title__icontains=q) | qs.filter(company__icontains=q) | qs.filter(skills__icontains=q)
        if location: qs=qs.filter(location__icontains=location)
        return qs

class ApplicationViewSet(viewsets.ModelViewSet):
    queryset=Application.objects.all().order_by('-created_at')
    serializer_class=ApplicationSerializer

@api_view(['GET'])
def dashboard(request):
    return Response({
      'jobs':Job.objects.filter(is_active=True).count(),
      'applications':Application.objects.count(),
      'interviews':Application.objects.filter(status='interview').count(),
      'offers':Application.objects.filter(status='offer').count(),
      'recent_jobs':JobSerializer(Job.objects.filter(is_active=True).order_by('-created_at')[:5],many=True).data
    })

@api_view(['POST'])
@parser_classes([MultiPartParser,FormParser,JSONParser])
def analyze_resume(request):
    uploaded=request.FILES.get('file')
    raw=request.data.get('text','')
    filename='pasted-text'
    if uploaded:
        filename=uploaded.name
        if uploaded.size > 5*1024*1024: return Response({'error':'File must be 5 MB or smaller.'},status=400)
        ext=filename.lower().rsplit('.',1)[-1]
        try:
            data=uploaded.read()
            if ext=='pdf':
                import fitz
                doc=fitz.open(stream=data,filetype='pdf')
                raw='\\n'.join(p.get_text() for p in doc)
            elif ext=='docx':
                from docx import Document
                import io
                doc=Document(io.BytesIO(data))
                raw='\\n'.join(p.text for p in doc.paragraphs)
            elif ext=='txt': raw=data.decode('utf-8',errors='ignore')
            else: return Response({'error':'Supported formats: PDF, DOCX, TXT.'},status=400)
        except Exception: return Response({'error':'Could not read this file.'},status=400)
    if not raw.strip(): return Response({'error':'Upload a resume or paste resume text.'},status=400)
    score,skills=score_resume(raw)
    summary=ask_ai('Summarize this resume and suggest improvements:\\n'+raw[:10000],
                   f'Found {len(skills)} recognized skills. Add measurable project outcomes, role-specific keywords and clear experience details.')
    obj=ResumeAnalysis.objects.create(filename=filename,extracted_text=raw[:30000],skills=skills,score=score,summary=summary)
    return Response({'id':obj.id,'filename':filename,'score':score,'skills':skills,'summary':summary})

@api_view(['POST'])
def matching(request):
    resume_skills=request.data.get('skills',[])
    jobs=Job.objects.filter(is_active=True)
    results=[]
    for job in jobs:
        required=[x.strip() for x in job.skills.split(',') if x.strip()]
        matched=[s for s in required if any(s.lower()==r.lower() for r in resume_skills)]
        score=round(100*len(matched)/max(1,len(required))) if required else 0
        results.append({'job':JobSerializer(job).data,'score':score,'matched_skills':matched,'missing_skills':[s for s in required if s not in matched]})
    return Response(sorted(results,key=lambda x:x['score'],reverse=True))

@api_view(['POST'])
def skill_analysis(request):
    have=request.data.get('skills',[])
    target=request.data.get('target_role','Software Developer')
    jobs=Job.objects.filter(is_active=True)
    needed=set()
    for j in jobs:
        needed.update(x.strip() for x in j.skills.split(',') if x.strip())
    missing=sorted(s for s in needed if s.lower() not in [h.lower() for h in have])
    return Response({'target_role':target,'current_skills':have,'recommended_skills':missing[:12],
      'message':f'Prioritize {", ".join(missing[:3]) if missing else "advanced projects and interview practice"} for your target role.'})

@api_view(['POST'])
def roadmap(request):
    skills=request.data.get('skills',[])
    role=request.data.get('target_role','Software Developer')
    fallback={'title':f'30-day roadmap for {role}','weeks':[
      {'week':1,'focus':'Core foundations','tasks':['Review programming fundamentals','Practice SQL queries','Build a small REST API']},
      {'week':2,'focus':'Role-specific skills','tasks':['Study the top missing skills','Build one feature using those skills','Write tests']},
      {'week':3,'focus':'Portfolio project','tasks':['Build a full-stack feature','Document architecture','Push code to GitHub']},
      {'week':4,'focus':'Interview readiness','tasks':['Practice technical questions','Complete two mock interviews','Improve resume and apply']}]}
    return Response({'roadmap':fallback,'based_on':skills})

@api_view(['POST'])
def interview(request):
    question=request.data.get('question','Explain a project you built.')
    answer=request.data.get('answer','')
    prompt=f'Evaluate this interview answer. Give score out of 10, strengths, gaps, improved answer. Question: {question}\\nAnswer: {answer}'
    fallback={'score':5 if len(answer)>80 else 2,'strengths':['You attempted the question.'],'gaps':['Add a clear structure','Include a specific example and measurable result'],'improved_answer':'Use the STAR structure: Situation, Task, Action, Result. Explain your own contribution and the outcome.'}
    result=ask_ai(prompt,str(fallback))
    return Response({'question':question,'feedback':result if isinstance(result,str) else fallback})

@api_view(['POST'])
def career_chat(request):
    message=request.data.get('message','')
    reply=ask_ai(message,'I can help with job matching, resume improvements, skill gaps, learning plans and interview preparation. Add jobs and analyze your resume to get personalized results.')
    return Response({'reply':reply})

@api_view(['GET'])
def health(request): return Response({'status':'ok','service':'CareerOS AI API'})
