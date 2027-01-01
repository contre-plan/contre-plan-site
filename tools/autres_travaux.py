"""Page unique « Autres travaux » (décembre 2026).

Elle remplace 15 pages « analyse-devis-… » que Google n'indexait plus. Les anciennes adresses
renvoient vers la bonne section (redirection immédiate). Les textes viennent des anciennes pages,
gardées dans tools/nouveaux_guides.py mais plus publiées.
"""
SLUG = "analyse-devis-autres-travaux"
GARDEES = ["analyse-devis-salle-de-bain", "analyse-devis-pompe-a-chaleur", "analyse-devis-isolation",
           "analyse-devis-toiture", "analyse-devis-fenetres", "analyse-devis-extension"]

TITLE = "Devis de travaux : quoi vérifier, métier par métier"
H1 = "Devis de travaux : les points à vérifier, métier par métier"
DESC = "Cuisine, électricité, carrelage, façade, terrasse, piscine, poêle… Pour 15 types de travaux, les lignes à vérifier sur le devis avant de signer."
LEAD = "Quinze types de travaux, et pour chacun ce que je cherche en premier sur le devis, une ligne typique à faire préciser et la question à poser."

# (ancienne page, ancre, titre, points à vérifier, ligne floue, à demander, bon à savoir)
SECTIONS = [
 ("Intérieur", [
  ("cuisine", "Cuisine", [
    "<b>Deux taux de TVA</b> dans un logement de plus de 2 ans : 10 % pour le plan de travail, l'évier, les meubles sous plan fixés au bâti et leur pose, 20 % pour l'électroménager, même encastré.",
    "<b>Les circuits électriques</b> : un circuit de 32 A pour la plaque, un circuit chacun pour le four et le lave-vaisselle.",
    "<b>La hotte</b> : évacuation dehors, avec gaine et percement, ou recyclage.",
    "<b>La dépose de l'ancienne cuisine</b> et la prise de cotes sur place avant fabrication."],
   "Pose et raccordements : forfait 1 200 € TTC.", "la liste des raccordements inclus et le taux de TVA de chaque partie.",
   "Signée en magasin ou sur une foire, une cuisine n'ouvre pas de délai de rétractation légal. Relisez avant, pas après."),
  ("electricite", "Électricité", [
    "<b>Le tableau</b> : nombre de rangées, et au moins 20 % de place libre en maison individuelle.",
    "<b>Les différentiels 30 mA</b> : au moins deux, dont un type A pour la plaque et le lave-linge.",
    "<b>Les prises et points lumineux</b> comptés pièce par pièce, pas en total global.",
    "<b>Les saignées et rebouchages</b> : qui les fait, et jusqu'à quelle finition."],
   "Remplacement du tableau électrique : forfait.", "le schéma du tableau prévu, circuit par circuit.",
   "La norme NF C 15-100 n'oblige pas à tout refaire, mais tout ce qui est créé ou refait doit la respecter. Le Consuel est exigé pour une installation neuve, ou une rénovation complète si le gestionnaire du réseau a coupé l'alimentation."),
  ("plomberie-chauffe-eau", "Plomberie et chauffe-eau", [
    "<b>Le contenu du forfait</b> : alimentations, évacuations, points d'eau, robinets d'arrêt.",
    "<b>Le groupe de sécurité neuf</b> avec un ballon neuf, et son raccordement à l'évacuation.",
    "<b>La dépose de l'ancien ballon</b>, souvent oubliée.",
    "<b>Pour un thermodynamique</b> : volume du local, condensats et bruit."],
   "Remplacement chauffe-eau 200 L, fourniture et pose : 1 450 € TTC.", "la marque, la référence, et le détail entre fourniture, pose et accessoires.",
   "Depuis le 1er septembre 2026, MaPrimeRénov' « par geste » ne finance plus un chauffe-eau thermodynamique. Une prime CEE peut rester possible."),
  ("carrelage", "Carrelage", [
    "<b>La préparation du support</b> : dépose, ragréage avec son épaisseur, primaire. Dans une maison ancienne humide, voir <a href=\"guide-refaire-sol-maison-ancienne-humide.html\">ce que le devis doit prévoir pour le sol</a>.",
    "<b>Les chutes</b>, visibles sur le devis et pas cachées dans la surface.",
    "<b>La référence du carrelage</b>, ou un prix de fourniture plafond si vous choisissez plus tard.",
    "<b>L'étanchéité</b> chiffrée à part en zone de douche."],
   "Pose carrelage 45 m², fourniture et pose : 3 600 € TTC.", "les quantités séparées pour la préparation, la fourniture, la pose et les plinthes.", ""),
  ("parquet", "Parquet", [
    "<b>Le mode de pose</b> : flottante, collée ou clouée. Chacun a sa norme.",
    "<b>L'humidité du support</b> : une mesure est-elle prévue avant la pose ? Sur un sol de maison ancienne, commencez par <a href=\"guide-refaire-sol-maison-ancienne-humide.html\">chercher d'où vient l'humidité</a>.",
    "<b>La sous-couche</b> et sa référence. En appartement, la copropriété impose souvent une performance acoustique.",
    "<b>Les plinthes, les seuils et la découpe des portes</b> si le sol monte."],
   "Pose parquet chêne contrecollé 45 m², préparation du sol comprise : 3 900 € TTC.", "ce que contient la « préparation » : ragréage, mesure d'humidité, dépose ?",
   "Sur un sol chauffant, une pose flottante demande l'accord explicite du fabricant du parquet."),
  ("peinture", "Peinture", [
    "<b>L'état de finition</b> A, B ou C du NF DTU 59.1. Si rien n'est écrit, c'est en général B, le courant.",
    "<b>Les m² par pièce</b>, murs et plafonds séparés.",
    "<b>Le nombre de couches</b> : souvent une impression puis deux finitions.",
    "<b>La marque et la gamme</b> de la peinture."],
   "Peinture séjour, murs et plafond : 1 450 € TTC.", "la surface, la préparation, l'état de finition et la référence de la peinture.",
   "Avant 1949, d'anciennes peintures peuvent contenir du plomb. Donnez le constat (CREP) à l'entreprise si vous l'avez."),
  ("vmc", "VMC", [
    "<b>Le type exact</b> : autoréglable, hygro A, hygro B ou double flux, avec la référence du caisson.",
    "<b>Les bouches</b> dans chaque pièce humide et les entrées d'air dans les pièces principales en simple flux.",
    "<b>Le rejet dehors</b>, en toiture ou en façade, jamais dans les combles.",
    "<b>L'isolation des gaines</b> en combles froids."],
   "Installation VMC hygro, fourniture et pose : 1 200 € TTC.", "hygro A ou B, le nombre de bouches, et où sort l'air.", ""),
  ("mur-porteur", "Ouverture d'un mur porteur", [
    "<b>La note de calcul</b> : qui la fait, et est-elle comprise ?",
    "<b>L'étaiement</b> pendant les travaux.",
    "<b>La poutre et ses appuis</b>, avec le profil issu du calcul.",
    "<b>Les reprises</b> : enduits, sols et réseaux qui passaient dans le mur."],
   "Ouverture mur porteur 2,40 m avec IPN : forfait 3 800 € TTC.", "la note de calcul avant le démarrage et le détail par poste.",
   "En copropriété, il faut en principe l'accord de l'assemblée générale. Je vérifie que l'étude est prévue et chiffrée, mais je ne fais pas le calcul de structure : c'est le métier du bureau d'études."),
 ]),
 ("Extérieur et agrandissement", [
  ("ravalement-facade", "Ravalement de façade", [
    "<b>Les surfaces façade par façade</b>, ouvertures déduites ou non. Recalculez : longueur × hauteur.",
    "<b>Les fissures</b> au mètre linéaire, avec la méthode de reprise.",
    "<b>L'échafaudage</b> et, s'il déborde sur la rue, qui demande l'autorisation.",
    "<b>La finition</b> : marque, référence et classe du produit."],
   "Ravalement complet façades : 180 m², 48 € le m².", "une ligne par opération, avec les surfaces de chaque façade.",
   "Refaire l'enduit sur plus de 50 % d'une façade oblige en principe à l'isoler, avec des exceptions. Un simple nettoyage ou une peinture ne déclenche rien."),
  ("terrasse", "Terrasse", [
    "<b>Le terrassement</b> : profondeur, et évacuation des terres comprise ou non.",
    "<b>Pour une dalle</b> : hérisson, épaisseur, ferraillage, joints et pente vers l'extérieur.",
    "<b>Pour du bois</b> : classe d'emploi, écart entre lambourdes, ventilation, visserie inox.",
    "<b>L'eau de pluie</b> : où part-elle ?"],
   "Terrasse béton 25 m², terrassement et finition compris : forfait 4 500 € TTC.", "l'épaisseur de la dalle, le ferraillage, la pente et qui évacue les terres.",
   "De plain-pied et non couverte, une terrasse ne demande en principe pas d'autorisation, sauf règles locales."),
  ("veranda", "Véranda", [
    "<b>La dalle</b> : comprise, ou laissée à votre charge ?",
    "<b>Le raccord d'étanchéité</b> au mur existant.",
    "<b>Le vitrage de toiture</b> : feuilleté, avec une protection contre la surchauffe.",
    "<b>Les eaux pluviales</b> : chéneau, descente et raccordement."],
   "Véranda aluminium 15 m², fourniture et pose : 24 000 € TTC.", "le détail par poste, les références des vitrages et qui prépare le dossier de mairie.",
   "La TVA est à 20 %, comme pour toute surface créée. Voir aussi <a href=\"analyse-devis-extension.html\">le devis d'extension</a>."),
  ("piscine", "Piscine", [
    "<b>Le terrassement</b> et le prix prévu si le sol est rocheux.",
    "<b>La structure et le revêtement</b> : radier, parois, liner ou membrane.",
    "<b>Le dispositif de sécurité</b>, obligatoire pour un bassin enterré privé non clos, avec sa norme.",
    "<b>Les plages et margelles</b>, souvent chiffrées à part."],
   "Piscine 8 × 4 m clés en main : 32 000 € TTC.", "l'hypothèse de sol retenue et ce que « clés en main » laisse dehors.",
   "Au-delà de 10 m² et jusqu'à 100 m², il faut en principe une déclaration préalable. La TVA est à 20 %."),
  ("fosse-septique", "Assainissement individuel", [
    "<b>L'avis favorable du SPANC</b> avant de signer, et la même filière sur le devis.",
    "<b>Le numéro d'agrément</b> si le dispositif est agréé (micro-station, filtre compact).",
    "<b>L'ancienne fosse</b> : vidange, comblement ou évacuation.",
    "<b>L'entretien annuel</b> et la consommation électrique, à comparer autant que le prix de pose."],
   "Micro-station 5 EH, terrassement compris : 9 800 € TTC.", "le modèle, l'agrément, et ce qui est facturé en plus si on trouve de la roche.",
   "Installation non conforme : 1 an pour faire les travaux après l'achat d'une maison, 4 ans si le SPANC a relevé un danger pour la santé ou un risque pour l'environnement."),
 ]),
 ("Énergie", [
  ("panneaux-solaires", "Panneaux solaires", [
    "<b>La production estimée</b> en kWh par an, avec l'orientation et la part autoconsommée retenues.",
    "<b>Les références</b> des panneaux et de l'onduleur, et leurs garanties.",
    "<b>L'étanchéité</b> de la toiture après la pose.",
    "<b>Les démarches</b> : mairie, raccordement, conformité électrique. Qui s'en charge ?"],
   "Centrale solaire 6 kWc clés en main : 14 900 € TTC.", "l'étude de production, le détail du matériel et la justification du taux de TVA.",
   "« Autofinancé » ou « rentable dès la première année » : prudence. La prime à l'autoconsommation est supprimée pour les demandes de raccordement déposées depuis le 5 juin 2026. Un devis qui la compte encore est à refaire."),
  ("poele", "Poêle à bois ou à granulés", [
    "<b>Le conduit</b> : tubé ou neuf, avec sa référence et sa longueur.",
    "<b>La distance de sécurité</b> avec la charpente et les planchers.",
    "<b>La sortie de toit</b> et la reprise d'étanchéité.",
    "<b>L'arrivée d'air</b>, surtout si vous avez une VMC."],
   "Poêle à granulés 8 kW posé, tubage compris : 5 900 € TTC.", "la fiche technique du poêle, les mètres de tubage et le taux de TVA ligne par ligne.",
   "Depuis le 1er septembre 2026, MaPrimeRénov' « par geste » ne finance plus les poêles. Une prime CEE peut rester possible, à demander avant de signer."),
 ]),
]
SLUGS = ["analyse-devis-" + s[0] for _, g in SECTIONS for s in g]

def corps(fourch):
    """fourch : fonction ancienne_page -> lignes de prix [(poste, texte)]"""
    out = ['<nav class="cp-metiers" aria-label="Aller à un type de travaux"><p>' + " · ".join(
        f'<a href="#{a}">{t}</a>' for _, g in SECTIONS for a, t, *_ in g) + "</p></nav>",
        '<p>Votre projet concerne une <a href="analyse-devis-salle-de-bain.html">salle de bain</a>, une <a href="analyse-devis-pompe-a-chaleur.html">pompe à chaleur</a>, une <a href="analyse-devis-isolation.html">isolation</a>, une <a href="analyse-devis-toiture.html">toiture</a>, des <a href="analyse-devis-fenetres.html">fenêtres</a> ou une <a href="analyse-devis-extension.html">extension</a> ? Chacun a sa page détaillée.</p>']
    for groupe, items in SECTIONS:
        out.append(f"<h2>{groupe}</h2>")
        for anc, titre, pts, ligne, demande, savoir in items:
            out.append(f'<h3 id="{anc}">{titre}</h3>\n<ul>' + "\n".join(f"<li>{p}</li>" for p in pts) + "</ul>")
            out.append(f"<p>Ligne à faire préciser : « {ligne} » <b>Demandez</b> {demande}</p>")
            if savoir: out.append(f"<p>{savoir}</p>")
            px = fourch("analyse-devis-" + anc)
            if px: out.append('<p class="cp-src">Ordres de grandeur, pose comprise sauf mention : ' + " ; ".join(f"{p} : {v}" for p, v in px) + ".</p>")
    out.append("<h2>Avant de comparer les prix</h2>\n<p>Les ordres de grandeur viennent de guides de prix publics 2025-2026 recoupés, en France métropolitaine et avant aides. Un devis hors fourchette n'est pas forcément anormal : l'accès, l'état de l'existant et la région jouent beaucoup. Il mérite une explication, pas un soupçon.</p>\n"
      "<p>Sauf indication contraire, ces travaux relèvent en principe de la TVA à 10 % dans un logement achevé depuis plus de 2 ans. Les cas à 5,5 % et 20 %, et les taux d'outre-mer, sont dans <a href=\"guide-tva-travaux-renovation.html\">le guide TVA</a>. Pour les travaux qui touchent la structure ou l'étanchéité, demandez aussi <a href=\"guide-verifier-assurance-decennale.html\">l'attestation décennale</a>.</p>")
    return "\n".join(out)

def redirection(ancre):
    cible = f"{SLUG}.html#{ancre}"
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Page déplacée | Contre-Plan</title>
<meta http-equiv="refresh" content="0; url={cible}">
<link rel="canonical" href="https://contre-plan.com/{SLUG}.html">
<meta name="viewport" content="width=device-width, initial-scale=1">
</head>
<body><p>Cette page a été déplacée : <a href="{cible}">voir la nouvelle page</a>.</p></body>
</html>
"""
