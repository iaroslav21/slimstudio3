# 📚 GHID: Cum să adaugi noi traduceri

## 1️⃣ IDENTIFICĂ CHEIA

Pentru fiecare text care trebuie tradus, alege o cheie simplă:
```
nav_home      (pentru link-ul acasă)
nav_services  (pentru link-ul servicii)
hero_title    (pentru titlul hero)
```

## 2️⃣ ADAUGĂ LA translations.js

Deschide `translations.js` și adaugă în fiecare limbă:

```javascript
const translations = {
  ro: {
    "new_key": "Text în limba Română",
    // alte chei...
  },
  ru: {
    "new_key": "Текст на русском языке",
    // alte chei...
  },
  en: {
    "new_key": "Text in English",
    // alte chei...
  }
};
```

## 3️⃣ ACTUALIZEAZĂ HTML

În `slim_studio_scroll_site.html`, adaugă atributul corespunzător:

### Pentru text standard:
```html
<h1 data-i18n="new_key">Text în limba Română</h1>
```

### Pentru placeholder:
```html
<input type="text" data-i18n-placeholder="new_key" placeholder="Text în limba Română">
```

### Pentru title (tooltip):
```html
<button data-i18n-title="new_key" title="Text în limba Română">Click</button>
```

### Pentru value de input:
```html
<input type="text" data-i18n-value="new_key" value="Text în limba Română">
```

### Pentru select option:
```html
<select>
  <option data-i18n="new_key">Text în limba Română</option>
</select>
```

### Pentru HTML complex (nu doar text):
```html
<div data-i18n-html="new_key">
  <strong>Text în limba Română</strong> cu HTML
</div>
```

## 4️⃣ APELĂRI DINAMICE (JavaScript)

Dacă trebuie tradus text din JavaScript:

```javascript
// Obți traducerea
const text = window.i18n.t('new_key');

// Sau folosind funcția tr()
const text = tr('new_key');

// Cu parametri
const greeting = window.i18n.t('welcome', { name: 'Maria' });
// În translations: "welcome": "Bine ai venit, {{name}}!"
```

## 5️⃣ ASCULTĂ SCHIMBĂRI DE LIMBĂ

```javascript
window.addEventListener('languageChanged', (e) => {
  console.log('Limba schimbată în:', e.detail.lang);
  // Reîncarcă datele dacă necesară
});
```

## ✅ CHECKLIST

- [ ] Adăugat cheie în translations[ro]
- [ ] Adăugat cheie în translations[ru]
- [ ] Adăugat cheie în translations[en]
- [ ] Adăugat data-i18n* în HTML
- [ ] Testat schimbarea limbei (RO → RU → EN)
- [ ] Testat refresh pagina - limba persistă
- [ ] Console DevTools - nicio eroare

## 🔍 VERIFICARE

Deschide DevTools (F12) și rulează:
```javascript
// Verifica daca cheie exista
window.i18n.t('new_key');

// Verifica in limba Rusă
window.i18n.setLanguage('ru');
window.i18n.t('new_key');
```

## 📋 EXEMPLE REALE

### Exemplu 1: Buton nou
```html
<button data-i18n="btn_subscribe">Subscribe</button>

<!-- În translations.js: -->
ro: { "btn_subscribe": "Abonează-te" }
ru: { "btn_subscribe": "Подпишись" }
en: { "btn_subscribe": "Subscribe" }
```

### Exemplu 2: Input cu placeholder
```html
<input 
  type="email" 
  data-i18n-placeholder="email_placeholder"
  placeholder="Email"
>

<!-- În translations.js: -->
ro: { "email_placeholder": "email@exemplu.com" }
ru: { "email_placeholder": "email@пример.ru" }
en: { "email_placeholder": "email@example.com" }
```

### Exemplu 3: Mesaj dinamic
```javascript
function showError() {
  const msg = window.i18n.t('error_required_field');
  showToast(msg);
}

<!-- În translations.js: -->
ro: { "error_required_field": "Câmp obligatoriu!" }
ru: { "error_required_field": "Обязательное поле!" }
en: { "error_required_field": "Required field!" }
```

---

**Remember**: Sistemul i18n actualizează automat orice element cu `data-i18n*` la fiecare schimbare de limbă!
