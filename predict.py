import sys
import re
import joblib

def nettoyer(texte):
    texte = re.sub(r"<br\s*/?>", " ", str(texte))
    return re.sub(r"\s+", " ", texte).strip()

modele = joblib.load("modele_urgence_v2.joblib")
texte = " ".join(sys.argv[1:]) or input("Avis : ")
print("Niveau d'urgence :", modele.predict([nettoyer(texte)])[0])