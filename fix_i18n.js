#!/usr/bin/env node

/**
 * Fix i18n sistem - elimina cod vechi si integreaza noul sistem
 */

const fs = require('fs');
const path = require('path');

const htmlFile = './slim_studio_scroll_site.html';

let content = fs.readFileSync(htmlFile, 'utf8');

// 1. Elimina variabila globala currentLanguage
content = content.replace(/var currentLanguage='[^']+';/g, '');

// 2. Inlocuieste currentLanguage cu window.i18n.getLanguage()
content = content.replace(/currentLanguage/g, "window.i18n.getLanguage()");

// 3. Asigura-te ca scripturile sunt incarcare in ordinea corecta
// Gaseste sectiunea </body> si verifica script tags
const scriptOrder = `
<script src="translations.js"></script>
<script src="i18n-simple.js"></script>
</body>`;

content = content.replace(/<script src="translations\.js"><\/script>.*?<script src="i18n-simple\.js"><\/script>\s*<\/body>/s, scriptOrder);

// 4. Asigura-te ca tr() function este disponibila in global scope
const trFunction = `
function tr(key) {
  return window.i18n ? window.i18n.t(key) : key;
}`;

// Adauga tr() la inceputul sectiunii script daca nu exista
if (!content.includes('function tr(')) {
  const scriptStart = content.indexOf('<script>');
  if (scriptStart !== -1) {
    content = content.slice(0, scriptStart + 8) + trFunction + '\n' + content.slice(scriptStart + 8);
  }
}

fs.writeFileSync(htmlFile, content, 'utf8');
console.log('✅ i18n system fixed!');
