class SimpleI18n {
  constructor() {
    this.currentLang = localStorage.getItem('slim_lang') || 'ro';
    this.langs = ['ro', 'ru', 'en'];
    this.initializeEventListeners();
  }

  t(key, params = {}) {
    if (!translations || !translations[this.currentLang]) return key;
    let text = translations[this.currentLang][key] || translations.ro[key] || key;

    Object.keys(params).forEach(param => {
      text = text.replace(`{{${param}}}`, params[param]);
    });
    return text;
  }

  setLanguage(lang) {
    if (!this.langs.includes(lang) || !translations[lang]) return;
    this.currentLang = lang;
    localStorage.setItem('slim_lang', lang);
    this.updateUI();
    this.updateButtons();
    // Trigger custom event for any other listeners
    window.dispatchEvent(new CustomEvent('languageChanged', { detail: { lang } }));
  }

  getLanguage() {
    return this.currentLang;
  }

  updateUI() {
    // Update text content
    document.querySelectorAll('[data-i18n]').forEach(el => {
      const key = el.getAttribute('data-i18n');
      if (key && key !== '' && key !== '+key+') {
        el.textContent = this.t(key);
      }
    });

    // Update placeholders
    document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
      const key = el.getAttribute('data-i18n-placeholder');
      if (key) {
        el.placeholder = this.t(key);
      }
    });

    // Update titles
    document.querySelectorAll('[data-i18n-title]').forEach(el => {
      const key = el.getAttribute('data-i18n-title');
      if (key) {
        el.title = this.t(key);
      }
    });

    // Update values
    document.querySelectorAll('[data-i18n-value]').forEach(el => {
      const key = el.getAttribute('data-i18n-value');
      if (key) {
        el.value = this.t(key);
      }
    });

    // Update select options
    document.querySelectorAll('option[data-i18n]').forEach(el => {
      const key = el.getAttribute('data-i18n');
      if (key) {
        el.textContent = this.t(key);
      }
    });

    // Update any innerHTML elements
    document.querySelectorAll('[data-i18n-html]').forEach(el => {
      const key = el.getAttribute('data-i18n-html');
      if (key) {
        el.innerHTML = this.t(key);
      }
    });
  }

  updateButtons() {
    document.querySelectorAll('.lang-btn').forEach(btn => {
      const lang = btn.getAttribute('data-lang');
      btn.classList.toggle('active', lang === this.currentLang);
    });
  }

  initializeEventListeners() {
    document.addEventListener('click', (e) => {
      if (e.target.classList.contains('lang-btn')) {
        const lang = e.target.getAttribute('data-lang');
        if (lang) {
          this.setLanguage(lang);
        }
      }
    });
  }

  init() {
    if (typeof translations !== 'undefined' && translations) {
      this.updateUI();
      this.updateButtons();
    }
  }
}

window.i18n = new SimpleI18n();

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', () => {
    window.i18n.init();
  });
} else {
  window.i18n.init();
}
