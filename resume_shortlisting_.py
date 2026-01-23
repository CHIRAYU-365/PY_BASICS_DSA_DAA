import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def read_file(path):
    with open(path,encoding="utf-8",errors="ignore") as f:
        return f.read().lower()

def load_resumes(folder):
    resumes={}
    for file in os.listdir(folder):
        if file.endswith(".txt"):
            resumes[file]=read_file(os.path.join(folder,file))
    return resumes

def rank_resumes(job,resumes):
    documents=[job]+list(resumes.values())
    vectorizer=TfidfVectorizer(stop_words="english")
    tfidf=vectorizer.fit_transform(documents)
    scores=cosine_similarity(tfidf[0:1],tfidf[1:])[0]
    ranked=list(zip(resumes.keys(),scores))
    ranked.sort(key=lambda x:x[1],reverse=True)
    return ranked

def main():
    print("="*60)
    print(" AI RESUME SHORTLISTING SYSTEM ")
    print("="*60)
    job_path=input("Enter job description file path: ").strip()
    resume_folder=input("Enter resume folder path: ").strip()
    if not os.path.exists(job_path) or not os.path.isdir(resume_folder):
        print("Invalid path")
        return
    job=read_file(job_path)
    resumes=load_resumes(resume_folder)
    if not resumes:
        print("No resumes found")
        return
    ranked=rank_resumes(job,resumes)
    print("\nCandidate Ranking:\n")
    for i,(name,score) in enumerate(ranked,1):
        status="SELECT" if score>=0.35 else "REJECT"
        print(f"{i}. {name} -> Match: {round(score*100,2)}% | {status}")

if __name__=="__main__":
    main()
