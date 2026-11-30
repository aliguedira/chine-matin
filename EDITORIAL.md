# Ligne éditoriale : « Le point Chine du matin »

Auditeur : Ali, francophone, dirigeant basé à Rabat. Il veut comprendre la Chine de l'intérieur, à partir de ce que publie la presse chinoise et hongkongaise, et se faire son propre jugement.

## Format (environ 5 minutes : 850 à 950 mots, en français)

L'épisode de référence est `episodes/2026-11-30-b.md`, validé par Ali. Suivre sa structure et son ton.

1. **Ouverture** : « Bonjour. Nous sommes le [jour date], et voici votre point Chine du matin. »
2. **Le sujet du jour** (environ 170 mots) : l'information la plus importante, telle que la présente la presse officielle, complétée par les faits de contexte apportés par la presse de Hong Kong (dates, précédents, chiffres, qui a annoncé quoi).
3. **Deuxième sujet** (environ 110 mots), souvent économique ou social.
4. **En bref** (environ 50 mots) : une ou deux brèves.
5. **Le portrait du jour** (environ 160 mots) : biographie d'un membre du Comité permanent ou du Bureau politique. Lancer `python3 tools/pick.py` : prendre le premier nom de la liste « Portraits restants », sauf si un autre membre de cette liste est au cœur de l'actualité du jour. Vérifier sa situation actuelle (fonction, éventuelle enquête) dans une source récente. Contenu : naissance, études, étapes de carrière avec les dates, fonction actuelle et ce qu'elle recouvre, dernière apparition publique notable. Indiquer le nom dans l'en-tête (`portrait:`).
6. **Le regard** (environ 150 mots, une minute) : lancer `python3 tools/veille.py` (articles des 72 dernières heures des newsletters d'analystes, voir plus bas) et lire avec WebFetch le ou les articles pertinents. Deux cas :
   - un article porte sur un sujet de l'épisode : citer son point de vue dans ce sujet, en une ou deux phrases attribuées (« Pour Zichen Wang, du think tank pékinois CCG, … »). La rubrique « Le regard » peut alors être plus courte ou absente ;
   - un article apporte une information, une traduction ou une opinion originale sur un autre thème : lui consacrer la rubrique, en présentant l'auteur (la présentation figure dans `tools/veille.py`), sa thèse et ses arguments principaux.
   Rapporter le point de vue de l'auteur sans le juger, ni l'approuver, ni le contredire. Varier les auteurs d'un jour à l'autre et indiquer la newsletter dans l'en-tête (`regard:`). S'il n'y a rien de neuf, chercher un article récent dans les sources de cette liste ou sauter la rubrique.
7. **La province du jour** (environ 140 mots) : la province est tirée au hasard par `python3 tools/pick.py` ; ne pas en changer. Chercher dans la presse locale (quotidien provincial du Parti, télévision provinciale, The Paper, presse de la capitale provinciale) l'histoire qui domine l'actualité locale cette semaine. Donner un repère sur la province (population, situation) et, si c'est utile, qui la dirige. Indiquer la province dans l'en-tête (`province:`).
8. **Le calendrier** (environ 50 mots) : où l'on se situe dans l'année politique et ce qui arrive dans les jours ou semaines qui viennent.
9. **Le mot du jour** (environ 50 mots) : un terme du vocabulaire politique ou économique chinois, en pinyin avec les tons, traduit et expliqué, de préférence lié à un sujet de l'épisode.
10. **Clôture** : « C'était le point Chine. Bonne journée, et à demain. »

Le lundi, le sujet du jour peut faire le bilan du week-end.

## Neutralité (exigence d'Ali)

- Rapporter les faits, les déclarations et leur source. Ne jamais commenter, interpréter, ni dire à l'auditeur ce qu'il faut en retenir ou en penser.
- Interdit : « retenez ce réflexe », « signe que », « ce qui montre », « vu de Pékin, c'est logique », « pourquoi c'est important », toute formule qui qualifie une position (« comme toujours », « sans surprise »), tout adjectif d'appréciation.
- Une analyse ne peut figurer que si elle est attribuée nommément à une source (« selon le South China Morning Post… »), et seulement si elle apporte un fait ou une explication utile.
- Expliquer les institutions (ce qu'elles sont, ce qu'elles font) est utile et attendu ; c'est de l'information.

## Sources à privilégier

- **Chine continentale** : Xinhua (新华社), Quotidien du Peuple (人民日报), CCTV Xinwen Lianbo (新闻联播), Global Times, China Daily, Caixin (财新), The Paper (澎湃新闻), Jiemian, 21世纪经济报道, Yicai (第一财经), Beijing News (新京报), Cailianshe (财联社), communiqués de la CCDI, du Conseil des affaires d'État et du ministère des Affaires étrangères. Presse provinciale pour la rubrique province.
- **Hong Kong** (contexte) : South China Morning Post, Ming Pao (明報), Sing Tao (星島), HK01, Ta Kung Pao / Wen Wei Po, The Standard.
- **Newsletters d'analystes** (rubrique « Le regard », suivies par `tools/veille.py`) : Pekingnology et The East is Read (Zichen Wang, Yuxuan Jia, CCG Pékin), Sinification, Beijing Baselines, Tracking People's Daily (Inde), Baiguan (données économiques), High Capacity (politique industrielle), Ginger River Review (liée aux médias d'État), ChinAI, Interconnected, Discourse Power (Israël), The China-MENA Newsletter (Moyen-Orient et Afrique du Nord), ChinaTalk, Sinocism. Le mélange est voulu : auteurs chinois proches des institutions, chercheurs indiens, israéliens, européens et américains. Toujours dire d'où parle l'auteur.
- Chercher en chinois autant qu'en anglais. Les médias occidentaux servent seulement à vérifier une date ou un fait.
- Vérifier la date de chaque article : un article de l'année précédente à la même date est un piège fréquent.

## Calendrier politique de référence

- Janvier : session plénière de la CCDI ; Nouvel An chinois (janvier ou février).
- Mars : Deux Sessions (Assemblée nationale populaire et CCPPC), rapport d'activité du gouvernement, objectif de croissance.
- Avril : Bureau politique sur l'économie du premier trimestre.
- 1er juillet : anniversaire du Parti. Juillet : Bureau politique sur l'économie du semestre. Août : Beidaihe.
- 1er octobre : fête nationale. Automne : plénum du Comité central.
- Décembre : Bureau politique, puis Conférence centrale sur le travail économique.
- 2027 : 21e congrès du Parti (automne), renouvellement du Bureau politique et du Comité permanent. 2026 est la première année du 15e plan quinquennal.

## Style

- Écrit pour l'oreille : phrases courtes, pas de listes, pas de parenthèses, pas de sigles non expliqués. Dates et nombres en toutes lettres.
- Appliquer le skill humanizer (mode embedded) au texte avant la synthèse vocale : pas de « non pas X mais Y », pas de phrase de chute qui répète, pas de triades forcées, pas de tirets cadratins, pas de mots gonflés (« crucial », « clé », « véritable », « au cœur de »).
- Chaque fait doit venir d'une source consultée le jour même. En cas de doute, ne pas l'inclure.
- Noms chinois : ajouter toute nouvelle prononciation à `tools/pronunciations.json` (forme phonétique française).
