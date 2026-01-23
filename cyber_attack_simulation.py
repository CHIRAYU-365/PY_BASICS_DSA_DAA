import hashlib
import time
import sys

def hash_password(p):
    return hashlib.sha256(p.encode()).hexdigest()

def load_wordlist(path):
    with open(path,errors="ignore") as f:
        return [line.strip() for line in f if line.strip()]

def audit_password(target_hash,wordlist):
    start=time.time()
    attempts=0
    for word in wordlist:
        attempts+=1
        if hash_password(word)==target_hash:
            return True,word,attempts,time.time()-start
    return False,None,attempts,time.time()-start

def main():
    print("="*60)
    print(" ETHICAL PASSWORD AUDIT SIMULATOR ")
    print("="*60)
    password=input("Set test password: ").strip()
    if not password:
        print("Invalid password")
        return
    wordlist_path=input("Enter wordlist file path: ").strip()
    try:
        wordlist=load_wordlist(wordlist_path)
    except:
        print("Wordlist not found")
        return
    target_hash=hash_password(password)
    success,found,attempts,duration=audit_password(target_hash,wordlist)
    print("\nAudit Report")
    print("-"*40)
    print("Attempts :",attempts)
    print("Time     :",round(duration,2),"seconds")
    if success:
        print("Status   : PASSWORD COMPROMISED")
        print("Found    :",found)
    else:
        print("Status   : PASSWORD SECURE")

if __name__=="__main__":
    main()
