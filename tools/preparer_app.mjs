// Prépare le dossier www/ que Capacitor embarque dans les applis Android et iOS.
// Le site GitHub Pages reste servi depuis la racine du dépôt, sans changement.
//
// Ce que fait le script :
// 1. copie le jeu (index.html, data/, images/, assets/, pages légales) dans www/ ;
// 2. remplace le script Supabase chargé depuis un CDN par une copie locale
//    (l'appli démarre même si le CDN est lent ou bloqué) ;
// 3. retire la balise de statistiques Cloudflare, qui ne sert qu'au site web
//    (rien à déclarer dans les formulaires « données collectées » des stores).
import { cpSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const racine = join(dirname(fileURLToPath(import.meta.url)), '..');
const www = join(racine, 'www');

rmSync(www, { recursive: true, force: true });
mkdirSync(join(www, 'vendor'), { recursive: true });

for (const element of ['data', 'images', 'assets', 'favicon.ico', 'confidentialite.html', 'suppression-compte.html']) {
  const source = join(racine, element);
  if (existsSync(source)) cpSync(source, join(www, element), { recursive: true });
}

cpSync(
  join(racine, 'node_modules/@supabase/supabase-js/dist/umd/supabase.js'),
  join(www, 'vendor/supabase.js'),
);

let html = readFileSync(join(racine, 'index.html'), 'utf8');

const cdnSupabase = /<script src="https:\/\/cdn\.jsdelivr\.net\/npm\/@supabase\/supabase-js@2"/;
if (!cdnSupabase.test(html)) throw new Error('Script Supabase du CDN introuvable dans index.html');
html = html.replace(cdnSupabase, '<script src="vendor/supabase.js"');

const beacon = /<script[^>]*static\.cloudflareinsights\.com[^>]*><\/script>\s*/g;
html = html.replace(beacon, '');

writeFileSync(join(www, 'index.html'), html);
console.log('www/ prêt pour Capacitor');
