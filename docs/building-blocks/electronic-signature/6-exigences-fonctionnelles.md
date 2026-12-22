# 6. Exigences fonctionnelles

## 6.1 Signature des personnes

| Id | Exigence | Niveau |
|---|---|---|
| SIG-PER-01 | Le signataire voit le document avant de signer. | OBLIGATOIRE |
| SIG-PER-02 | Chaque signature exige une authentification propre, au niveau du tableau 4.4. | OBLIGATOIRE |
| SIG-PER-03 | Le certificat désigne le signataire par son identité pivot. | OBLIGATOIRE |
| SIG-PER-04 | Un mandataire signe en son nom propre, avec mention du mandat. | OBLIGATOIRE |
| SIG-PER-05 | La signature au niveau simple ou avancé est gratuite pour l'usager. | RECOMMANDÉ |

## 6.2 Cachet des administrations

| Id | Exigence | Niveau |
|---|---|---|
| SIG-CAC-01 | Un cachet est délivré à un organisme, sous la responsabilité d'une personne désignée. | OBLIGATOIRE |
| SIG-CAC-02 | L'usage d'un cachet est limité aux systèmes déclarés et journalisé acte par acte. | OBLIGATOIRE |
| SIG-CAC-03 | Tout acte délivré en ligne par une administration porte son cachet. | RECOMMANDÉ |

## 6.3 Vérification

| Id | Exigence | Niveau |
|---|---|---|
| SIG-VER-01 | La vérification est ouverte à tous, sans compte. | OBLIGATOIRE |
| SIG-VER-02 | Le résultat indique le signataire, la date, le niveau et l'état du certificat à la date de signature. | OBLIGATOIRE |
| SIG-VER-03 | Le document vérifié n'est pas conservé par le service de vérification. | OBLIGATOIRE |
| SIG-VER-04 | Un acte imprimé porte un code qui permet d'en contrôler le contenu. | RECOMMANDÉ |

## 6.4 Prestataires de confiance

| Id | Exigence | Niveau |
|---|---|---|
| SIG-PRE-01 | Un prestataire n'opère qu'après audit et inscription sur la liste de confiance. | OBLIGATOIRE |
| SIG-PRE-02 | Un prestataire signale toute compromission sous [24] heures. | OBLIGATOIRE |

## 6.5 Usage par les agents IA

| Id | Exigence | Niveau |
|---|---|---|
| SIG-AGT-01 | Un agent ne signe jamais au nom d'une personne. Il prépare le document et le présente à la signature. | OBLIGATOIRE |
| SIG-AGT-02 | Un agent peut déclencher le cachet d'une administration pour un type d'acte que celle-ci a expressément autorisé. | OPTIONNEL |
| SIG-AGT-03 | Un acte produit par un agent le mentionne. | OBLIGATOIRE |
| SIG-AGT-04 | Un agent peut vérifier un document par le service de vérification. | OPTIONNEL |

## 6.6 Mode contraint

| Id | Exigence | Niveau |
|---|---|---|
| SIG-CTR-01 | La signature d'une empreinte par USSD ou par application légère fonctionne en faible débit. | RECOMMANDÉ |
| SIG-CTR-02 | Un terminal habilité vérifie hors ligne le code imprimé d'un acte, à partir de certificats chargés à l'avance. | RECOMMANDÉ |
| SIG-CTR-03 | Une vérification hors ligne signale qu'elle ne tient pas compte des révocations récentes. | OBLIGATOIRE |

Créer une signature hors ligne : sans objet, la clé étant gardée à distance.
