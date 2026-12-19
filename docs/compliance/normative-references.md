# Références normatives

État : `Projet` · Mise à jour : `18/12/2026`

## Cadre légal et réglementaire togolais cité

| Référence | Objet | Exigences associées | Réserve de lecture |
|---|---|---|---|
| Loi n° 2018-026 du 7 décembre 2018 | Cybersécurité et lutte contre la cybercriminalité | Thème `SEC` (`B5`) | Rapprochement article par article à conduire avec l'ANCy et les juristes |
| Loi n° 2019-014 du 29 octobre 2019 | Protection des données à caractère personnel | `DAT-08`, `DAT-12`, `DAT-13` (`B5`), `B10`, `B13` | Rapprochement article par article à conduire avec l'IPDCP et les juristes |

## Normes techniques ouvertes citées

| Norme ou standard | Usage dans la TOGOSTACK | Références |
|---|---|---|
| OpenAPI 3.0+ | Description des interfaces de programmation REST | `ARC-01`, `INT-01`, `Médiateur FR-07` |
| RFC 9457 (*Problem Details*) | Format commun d'erreur HTTP | `INT-03` |
| W3C Trace Context et CloudEvents | Corrélation de bout en bout et publication asynchrone d'événements | `ARC-13`, `INT-04`, `B3` |
| OpenTelemetry | Format commun candidat des traces et de l'observabilité | `QUA-06`, `IA-05`, `RES-08`, `DA-28` |
| ISO 8601 (UTC) et UTF-8 | Format commun des dates et encodage des caractères | `ARC-08`, `B10` |
| ISO 3166, ISO 639, ISO 4217 et WGS 84 | Nomenclatures communes (pays, langues, devises) et coordonnées géographiques | `B10` |
| DCAT, Dublin Core et SKOS | Métadonnées des données et documents, et publication de la taxonomie nationale | `B10` |
| OAuth 2.0 (`RFC 6749`, `RFC 9700`) et OpenID Connect (`RFC 8414`, JWKS) | Authentification fédérée, PKCE obligatoire (`S256`), découverte, déconnexion | `SEC-02`, `IDN-EXT-03`, `Identité § 8.1` |
| OAuth 2.0 Token Exchange (`RFC 8693`) et Resource Indicators (`RFC 8707`) | Délivrance de jetons délégués et revendication `act` (mandat et délégation) | `INT-12`, `IDN-AGT-02`, `Identité § 8.5` |
| `RFC 9449` (DPoP), `RFC 8705` (mTLS), `RFC 7800` (`cnf`), `RFC 9728`, `RFC 7662`, `RFC 7009` | Preuve de possession, jetons liés au certificat client, métadonnées MCP et révocation | `IA-01`, `IA-12`, `IDN-EXT-01`, `Identité § 8` |
| MCP (*Model Context Protocol*) et A2A (*Agent2Agent*) | Connecteurs d'outils et cartes signées d'agents IA (versions arrêtées par l'acte de publication) | `IA-01`, `IA-10`, `IA-13`, `INT-13` à `INT-16` |
| WCAG 2.1 (niveau AA) | Accessibilité des interfaces destinées aux usagers | `QUA-09`, `B11` |
| HL7 FHIR | Format d'échange imposé à l'extension Santé (version R4 ou R5 ouverte en `DA-31`) | `DA-01`, `DA-31`, `B13` |

## Références méthodologiques GovStack

| Référence | Lien |
|---|---|
| GovStack Specifications | <https://specs.govstack.global/> |
| GovStack Information Mediator | <https://specs.govstack.global/information-mediator> |
| GovStack Identity | <https://specs.govstack.global/identity> |
| GovStack Specification Model & Template | <https://specs.govstack.global/architecture/5-specification-framework/5.4-specification-template> |
