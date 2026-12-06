
# NALDO AI
# Premier programme Python

def analyser_graphique(prix):
    if len(prix) < 2:
        return "Données insuffisantes"

    debut = prix[0]
    fin = prix[-1]

    if fin > debut:
        return "Tendance haussière"
    elif fin < debut:
        return "Tendance baissière"
    else:
        return "Marché stable"


prix = [100, 102, 104, 103, 106]

resultat = analyser_graphique(prix)

print("NALDO AI")
print("Analyse :", resultat)
