"""Shared English scorer for K4 search. Quadgram log-probs trained on Zipf-sampled concatenations of
the 10k common-word list (+K1-K3 plaintext). Usage: from score import score; score("TEXT") -> mean log10 prob per quadgram (higher=more English)."""
import math,random,os,pickle
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(H,"quad.pkl")
K="BETWEENSUBTLESHADINGANDTHEABSENCEOFLIGHTLIESTHENUANCEOFIQLUSIONITWASTOTALLYINVISIBLEHOWSTHATPOSSIBLETHEYUSEDTHEEARTHSMAGNETICFIELDTHEINFORMATIONWASGATHEREDANDTRANSMITTEDUNDERGROUNDTOANUNKNOWNLOCATIONDOESLANGLEYKNOWABOUTTHISTHEYSHOULDITSBURIEDOUTTHERESOMEWHEREWHOKNOWSTHEEXACTLOCATIONSLOWLYDESPERATELYSLOWLYTHEREMAINSOFPASSAGEDEBRISTHATENCUMBEREDTHELOWERPARTOFTHEDOORWAYWASREMOVEDWITHTREMBLINGHANDSIMADEATINYBREACHINTHEUPPERLEFTHANDCORNERANDTHENWIDENINGTHEHOLEALITTLEIINSERTEDTHECANDLEANDPEEREDINTHEHOTAIRESCAPINGFROMTHECHAMBERCAUSEDTHEFLAMETOFLICKERBUTPRESENTLYDETAILSOFTHEROOMWITHINEMERGEDFROMTHEMISTCANYOUSEEANYTHING"
def build():
    W=[l.strip().upper() for l in open(os.path.join(H,"words.txt")) if l.strip().isalpha()]
    wt=[1/(i+10) for i in range(len(W))]; rnd=random.Random(1)
    txt="".join(rnd.choices(W,wt,k=400000))+K*20
    cnt={}
    for i in range(len(txt)-3): q=txt[i:i+4]; cnt[q]=cnt.get(q,0)+1
    tot=sum(cnt.values()); floor=math.log10(0.01/tot)
    t={q:math.log10(c/tot) for q,c in cnt.items()}
    pickle.dump((t,floor),open(P,"wb"))
if not os.path.exists(P): build()
T,FL=pickle.load(open(P,"rb"))
def score(s):
    s=[c for c in s.upper() if c.isalpha()]; s="".join(s)
    n=len(s)-3
    return sum(T.get(s[i:i+4],FL) for i in range(n))/max(n,1)
if __name__=="__main__":
    for t in ["BETWEENSUBTLESHADINGANDTHEABSENCEOFLIGHT","XQZJKVWPLMBNXQZJKVWPLMBNQZXJKVWPLM","THEQUICKBROWNFOXJUMPSOVERTHELAZYDOG","EASTNORTHEASTBERLINCLOCKTHEREISASECRETMESSAGE"]:
        print(round(score(t),3),t)
