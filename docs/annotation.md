# Règles d'annotation

## Règles générales
- J'annote uniquement ce qui est écrit dans l'offre, sans deviner.
- Information absente : null. Liste vide : [].
- Je recopie les mots de l'offre sans traduire (sauf contract_type).

## Champ par champ
| Champ | Règle | Exemple |
|---|---|---|
| company | Nom usuel, sans slogan | "Amazon" |
| role | Sans « Stage », « Intern », « (H/F) » | "Développeur Backend" |
| location | Ville ou pays ; plusieurs : comme écrit. Télétravail seul : "remote" | "Lyon" |
| contract_type | internship, apprenticeship (alternance), permanent (CDI), fixed_term (CDD) | "internship" |
| start_date | Comme écrit ; null si seulement « dès que possible » | "mars 2027" |
| duration | Durée du contrat, pas les horaires hebdomadaires | "6 mois" |
| required_skills | Compétences techniques demandées | ["Python", "Git"] |
| preferred_skills | « un plus », « souhaité », « apprécié », "preferred" | ["Docker"] |

## Compétences
- Une compétence par élément, nom court : "Python", pas "maîtrise de Python".
- Incluses : langages, outils, frameworks, méthodes et domaines techniques.
- Exclues : qualités personnelles, langues parlées, diplômes.
- « Java ou Python » : je note les deux.
- Techno citée mais non demandée : notée.
- Citée comme exigée et comme un plus : exigée seulement.