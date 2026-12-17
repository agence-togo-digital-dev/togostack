# Références normatives

> **Sources :** `B4`/`B5`/`B6 v0.1`, `A5 v0.1`, `C_Identite v0.1`, `C_Mediateur v0.1.0`, `Catalogue v0.2` · **Disponibilité :** `Documentée`

## Cadre légal et réglementaire togolais cité

| Référence | Objet | Exigences associées | Réserve de lecture |
|---|---|---|---|
| **Loi n° 2018-026 du 7 décembre 2018** | Cybersécurité et lutte contre la cybercriminalité | Thème `SEC` | Rapprochement article par article à réaliser avec l'ANCy et les juristes |
| **Loi n° 2019-014 du 29 octobre 2019** | Protection des données à caractère personnel | `DAT-08`, `DAT-12`, `DAT-13` | Rapprochement article par article à réaliser avec l'IPDCP et les juristes |

## Normes techniques ouvertes citées dans les spécifications

| Norme / Standard | Usage dans la TOGOSTACK | Spécification(s) |
|---|---|---|
| **OpenAPI 3.0+** | Description des interfaces de service | `ARC-01`, `Médiateur FR-07` |
| **ISO 8601** (temps universel) & **UTF-8** | Formats communs de dates et d'encodage | `ARC-08` |
| **OAuth 2.0** (`RFC 6749`, `RFC 9700`) & **OpenID Connect** (`RFC 8414`, JWKS) | Authentification fédérée, PKCE obligatoire, découverte, fin de session | `SEC-02`, `Identité § 6` |
| **OAuth 2.0 Token Exchange (`RFC 8693`)** | Délivrance de jetons délégués et chaîne `act` | `Identité FR-13` à `FR-17`, `§ 6` |
| **RFC 9449 (`DPoP`)**, **RFC 8705 (`mTLS`)**, **RFC 7800 (`cnf`)** | Liaison de jeton à une clé ou un certificat client | `IA-12`, `Identité FR-09`, `FR-29` |
| **RFC 8707**, **RFC 9728**, **RFC 7662**, **RFC 7009** | Indicateurs de ressource, métadonnées MCP, introspection, révocation | `Identité § 6`, `§ 7` |
| **MCP** (*Model Context Protocol*) & **A2A** (*Agent2Agent*) | Connecteurs d'outils et cartes d'agents IA (versions fixées par l'acte `H2`) | `IA-01`, `IA-10`, `IA-13` |
| **WCAG 2.1 (niveau AA)** | Accessibilité des interfaces usager | `QUA-09` |
| **HL7 FHIR** (version R4/R5 ouverte en `DA-31`) | Format d'échange imposé pour l'extension Santé (`DA-01`) | `DA-01`, `DA-31`, `Catalogue J2` |
| **OpenTelemetry** (*candidat `DA-28`*) | Format commun de traces et d'observabilité (à trancher) | `QUA-06`, `IA-05`, `DA-28` |

## Références méthodologiques GovStack

- GovStack Specifications : <https://specs.govstack.global/>
- GovStack Information Mediator (alignement `1.1.1`) : <https://specs.govstack.global/information-mediator>
- GovStack Identity : <https://specs.govstack.global/identity>
- GovStack Specification Model & Template : <https://specs.govstack.global/architecture/5-specification-framework/5.4-specification-template>
