from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
router=DefaultRouter()
router.register('jobs',JobViewSet,basename='jobs')
router.register('applications',ApplicationViewSet,basename='applications')
urlpatterns=[
 path('',include(router.urls)),path('dashboard/',dashboard),path('resumes/analyze/',analyze_resume),
 path('matching/',matching),path('skills/analyze/',skill_analysis),path('learning/roadmap/',roadmap),
 path('interviews/evaluate/',interview),path('career/chat/',career_chat),path('health/',health)
]
