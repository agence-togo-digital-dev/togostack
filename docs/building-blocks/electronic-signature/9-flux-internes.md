# 9. Flux internes

## 9.1 Signature par un usager

1. Le service calcule l'empreinte du document et crée une demande.
2. L'usager consulte le document.
3. Il s'authentifie par TogoConnect au niveau exigé.
4. Le prestataire signe l'empreinte avec la clé de l'usager.
5. La brique horodate la signature.
6. Le service assemble le document signé et le remet à l'usager.

## 9.2 Délivrance d'un acte cacheté

1. L'administration produit l'acte.
2. Son système demande le cachet.
3. La brique cachette, horodate et ajoute le code de vérification.
4. L'acte est remis à l'usager et versé à l'archivage.

## 9.3 Vérification d'un acte imprimé

1. Le vérificateur lit le code avec un téléphone.
2. Le service affiche le contenu attesté et l'état du cachet.
3. Le vérificateur compare avec le papier.
