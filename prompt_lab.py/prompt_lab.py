"""ANiMExANiME Universe TECH - AI Prompt Lab.
Score & improve prompts locally, generate templates for any AI.
No API key needed. Optional: paste the improved prompt into Ollama or an official AI API using your own key in an env var.
Usage: python3 prompt_lab.py "write a story"   |   python3 prompt_lab.py --template tutor "fractions"
"""
import re, sys
TEMPLATES={
 'tutor':"You are a patient tutor. Explain {topic} to a beginner in 3 short steps, give one example, then ask one practice question.",
 'coder':"You are a senior developer. Write clean, commented code for: {topic}. Include how to run it and one test example. Do not invent APIs.",
 'story':"Write an original short story about {topic}. Tone: hopeful. Length: 300 words. End with a twist.",
 'summary':"Summarize {topic} in 5 bullet points for a busy student. Keep only verified facts and say what is uncertain.",
 'agent':"You are a careful agent. Goal: {topic}. Plan first, use only allowed tools, ask before any irreversible action, and report evidence."}
def score(p):
    checks=[('Clear action verb', bool(re.search(r'\b(write|explain|create|summarize|list|compare|plan|code)\b',p.lower()))),
    ('Specific topic/context', len(p.split())>=8),('Audience or tone', bool(re.search(r'beginner|student|professional|tone|style',p.lower()))),
    ('Format/length', bool(re.search(r'bullet|step|words|table|json|paragraph',p.lower()))),
    ('Constraints', bool(re.search(r'only|must|avoid|include|do not',p.lower())))]
    return sum(v for _,v in checks)*20, checks
def improve(p):
    return (f"Task: {p.strip()}\nAudience: a motivated beginner.\n"
            "Format: clear headings + bullet points, under 300 words.\n"
            "Constraints: be accurate, give one concrete example, state uncertainty, do not invent facts.")
def main():
    args=sys.argv[1:]
    if not args: print(__doc__); print(improve('explain how local AI works')); return
    if args[0]=='--template' and len(args)>=3:
        print(TEMPLATES.get(args[1],TEMPLATES['tutor']).format(topic=' '.join(args[2:]))); return
    p=' '.join(args); s,checks=score(p)
    print(f'Prompt score: {s}/100')
    for name,ok in checks: print(('OK  ' if ok else 'ADD ')+name)
    print('\nImproved prompt:\n'+improve(p))
if __name__=='__main__': main()
