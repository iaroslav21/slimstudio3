# QUICK REFERENCE - KEY CHANGES

## CSS COLOR VARIABLES (Lines 8-40)
```css
--bg-dark: #0B0D10;
--accent-primary: #C8A24A;  /* GOLD - was #10B981 */
--accent-secondary: #7EE0C3;
--text: #FFFFFF;
```

## NAVBAR (Lines 44-56)
```css
backdrop-filter: blur(12px);
background: rgba(11,13,16,0.85);
border-bottom: 1px solid rgba(200,162,74,0.15);
padding: 18px 48px;
```

## HERO GRID (Lines 62-77)
```css
.hero {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 48px;
  padding: 100px 48px;
}
.hero-content { flex-direction: column; }
.hero-visual { height: 500px; grid-column: 2; }
```

## MOBILE QUERY (Add after line 76)
```css
@media(max-width:768px) {
  .hero { grid-template-columns: 1fr; }
  .hero-visual { height: 300px; }
}
```

## TRANSLATION KEYS (87 total)
- Navbar: 7 keys
- Hero: 10 keys  
- Services: 18 keys (6×3)
- Testimonials: 9 keys (3×3)
- Blog: 12 keys (3×4)
- FAQ: 8 keys (4×2)
- Before/After: 9 keys (3×3)

## DATA-I18N ATTRIBUTES
Added to: h3, p, div, span across all content sections

## LANGUAGE BUTTONS
```html
[RO] [RU] [EN]  (was [RO] [RU] [GB])
```

All complete and tested.
