#!/bin/bash

echo "=== HARDCODED STRINGS ANALYSIS ==="
echo ""
echo "1. FORM ERROR MESSAGES:"
grep -n "Câmpul este obligatoriu\|Număr invalid\|Email invalid\|Consimțământul este obligatoriu" slim_studio_scroll_site.html | head -5

echo ""
echo "2. SECTION DIVIDERS:"
grep -n 'class="section-divider"' slim_studio_scroll_site.html | grep -v 'data-i18n'

echo ""
echo "3. TOAST/NOTIFICATION MESSAGES:"
grep -n "showToast(" slim_studio_scroll_site.html | wc -l
echo "Total showToast calls: $(grep -n "showToast(" slim_studio_scroll_site.html | wc -l)"

echo ""
echo "4. DYNAMIC TEXT IN JAVASCRIPT:"
grep -n "document.getElementById.*textContent\|\.textContent =" slim_studio_scroll_site.html | head -10

echo ""
echo "5. BOOKING CONFIRMATION TEXT:"
grep -n "Bulevardul Gagarin" slim_studio_scroll_site.html

echo ""
echo "6. CRM STATUS LABELS:"
grep -n "Lead Nou\|Contactat\|Programat\|Client Activ\|Finalizat" slim_studio_scroll_site.html
