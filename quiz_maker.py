import random
import re

def load_content(path):
    with open(path,encoding="utf-8",errors="ignore") as f:
        text=f.read()
    sentences=re.split(r"[.!?]",text)
    return [s.strip() for s in sentences if len(s.strip())>30]

def generate_mcq(sentence,options):
    words=sentence.split()
    key=random.choice(words)
    question=sentence.replace(key,"_____")
    opts=random.sample(options,3)+[key]
    random.shuffle(opts)
    return question,opts,key

def generate_fill(sentence):
    words=sentence.split()
    key=random.choice(words)
    return sentence.replace(key,"_____"),key

def quiz(content):
    score=0
    options_pool=list(set(" ".join(content).split()))
    for q in random.sample(content,min(5,len(content))):
        if random.choice([True,False]):
            question,opts,answer=generate_mcq(q,options_pool)
            print("\nMCQ:",question)
            for i,o in enumerate(opts,1):
                print(i,o)
            choice=input("Answer: ").strip()
            if choice.isdigit() and opts[int(choice)-1]==answer:
                score+=1
        else:
            question,answer=generate_fill(q)
            print("\nFill:",question)
            if input("Answer: ").strip()==answer:
                score+=1
    return score

def main():
    print("="*60)
    print(" AI QUIZ GENERATOR ")
    print("="*60)
    path=input("Enter content file path: ").strip()
    try:
        content=load_content(path)
    except:
        print("Invalid file")
        return
    score=quiz(content)
    print("\nFinal Score:",score)

if __name__=="__main__":
    main()
