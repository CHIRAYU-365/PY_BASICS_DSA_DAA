import re
import math
import string
from collections import Counter

COMMON_PASSWORDS={"password","123456","12345678","admin","qwerty","abc123","letmein","welcome","iloveyou"}

def calculate_entropy(password):
    pool=0
    if re.search(r"[a-z]",password): pool+=26
    if re.search(r"[A-Z]",password): pool+=26
    if re.search(r"[0-9]",password): pool+=10
    if re.search(r"[^a-zA-Z0-9]",password): pool+=32
    return round(len(password)*math.log2(pool),2) if pool else 0

def has_sequential_chars(password):
    sequences=[string.ascii_lowercase,string.ascii_uppercase,string.digits]
    for seq in sequences:
        for i in range(len(seq)-2):
            if seq[i:i+3] in password:
                return True
    return False

def has_repeated_chars(password):
    counts=Counter(password)
    return max(counts.values())>len(password)*0.4

def score_password(password):
    score=0
    feedback=[]
    length=len(password)
    if length>=12: score+=25
    elif length>=8:
        score+=15
        feedback.append("Increase length to 12+ characters")
    else:
        feedback.append("Password too short")
    if re.search(r"[a-z]",password): score+=10
    else: feedback.append("Add lowercase letters")
    if re.search(r"[A-Z]",password): score+=10
    else: feedback.append("Add uppercase letters")
    if re.search(r"[0-9]",password): score+=10
    else: feedback.append("Add numbers")
    if re.search(r"[^a-zA-Z0-9]",password): score+=15
    else: feedback.append("Add special characters")
    if password.lower() in COMMON_PASSWORDS:
        feedback.append("Password is commonly used")
        score-=30
    if has_sequential_chars(password):
        feedback.append("Sequential characters detected")
        score-=10
    if has_repeated_chars(password):
        feedback.append("Too many repeated characters")
        score-=10
    entropy=calculate_entropy(password)
    if entropy>=60: score+=10
    else: feedback.append("Low entropy")
    score=max(0,min(100,score))
    return score,entropy,feedback

def main():
    print("="*55)
    print(" ADVANCED PASSWORD STRENGTH ANALYZER ")
    print("="*55)
    password=input("Enter password to analyze: ").strip()
    if not password:
        print("Password cannot be empty.")
        return
    score,entropy,feedback=score_password(password)
    print("\nStrength Score :",score,"/ 100")
    print("Entropy        :",entropy,"bits")
    if score>=80: print("Status         : VERY STRONG")
    elif score>=60: print("Status         : STRONG")
    elif score>=40: print("Status         : MODERATE")
    else: print("Status         : WEAK")
    if feedback:
        print("\nImprovements Needed:")
        for f in feedback: print("-",f)
    else:
        print("\nNo issues detected.")

if __name__=="__main__":
    main()
