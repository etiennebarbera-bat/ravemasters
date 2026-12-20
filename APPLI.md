# Applis Android et iOS (Capacitor)

Le jeu web (`index.html`) est empaqueté tel quel dans une appli native avec [Capacitor 9](https://capacitorjs.com).
Le site GitHub Pages ne change pas.

## Ce qu'il y a dans le dépôt

| Élément | Rôle |
| --- | --- |
| `capacitor.config.json` | Nom de l'appli et identifiant (`fr.ravemaster.app`, **définitif une fois publié**) |
| `tools/preparer_app.mjs` | Copie le jeu dans `www/`, embarque Supabase en local, retire les statistiques Cloudflare |
| `android/`, `ios/` | Projets natifs générés par Capacitor |
| `resources/` | Icône et écran de démarrage source (`npm run app:icones` régénère toutes les tailles) |
| `.github/workflows/appli-android.yml` | Construit un APK de test à chaque modification (onglet Actions) |
| `supabase/migrations/…_delete_my_account.sql` | Fonction de suppression de compte, à exécuter une fois dans Supabase |
| `confidentialite.html`, `suppression-compte.html` | Pages publiques exigées par les stores |

## Commandes (Node 24 ou plus)

```
npm install
npm run app:sync      # après chaque modification du jeu
npm run app:android   # ouvre Android Studio
npm run app:ios       # ouvre Xcode (Mac uniquement)
```

## Tester sur Android sans rien installer

Onglet **Actions** du dépôt > dernier passage « Appli Android (test) » > artefact `rave-master-android-test`.
Dézipper, copier l'APK sur le téléphone et l'ouvrir.

## Avant la publication

- Exécuter le fichier SQL de suppression de compte dans Supabase.
- Remplacer les `[…]` des pages légales (éditeur, e-mail de contact, région Supabase).
- Le lien de confirmation d'e-mail ouvre le site web : le joueur confirme puis se connecte dans l'appli.
- Version publiée sur Play : APK/AAB signé avec une clé d'upload (Android Studio > Build > Generate Signed Bundle).
