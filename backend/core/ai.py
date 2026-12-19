import os
from django.conf import settings

def ask_ai(prompt, fallback):
    key=getattr(settings,'OPENAI_API_KEY','')
    if not key: return fallback
    try:
        from openai import OpenAI
        client=OpenAI(api_key=key)
        response=client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[{'role':'system','content':'You are CareerOS AI, a careful career assistant. Do not invent job facts. Be concise.'},
                      {'role':'user','content':prompt}],
            temperature=0.3)
        return response.choices[0].message.content or fallback
    except Exception:
        return fallback

def extract_skills(text):
    catalog=['Python','JavaScript','React','Django','SQL','HTML','CSS','Java','Node.js','Git','REST API','AWS','Docker','Machine Learning','Excel']
    low=text.lower()
    return [s for s in catalog if s.lower() in low]

def score_resume(text):
    skills=extract_skills(text)
    score=min(95, 25 + len(skills)*5 + (10 if 'project' in text.lower() else 0) + (10 if 'education' in text.lower() else 0))
    return score, skills
