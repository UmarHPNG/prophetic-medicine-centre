# Prophetic Medicine Centre website

Static, bilingual (English / Arabic RTL) site generated from one content source.

    pip install jinja2
    python3 build.py        # writes ./out  (en/, ar/, assets/, sitemap.xml, robots.txt)

Deploy `out/` to any static host (Vercel: Output Directory = `out`, Build Command = `pip install jinja2 && python3 build.py`).

- `content/`   all copy, in English and Arabic side by side (topics, hadith library, shop, services, pages, UI strings)
- `templates/` Jinja2 templates, one per page type
- `static/`    CSS (logical properties for RTL) and app.js (cart, checkout, booking, search, portal)
- Set `SITE_URL` in build.py once the domain is confirmed for absolute canonical / hreflang URLs.

Before launch: replace sample products, prices and clinician roles; get scholar sign-off on every
Qur'an/hadith entry (all marked "awaiting verification"); medical editor review of all clinical copy;
connect forms, payments, booking and the patient portal to real back-end services.

## Going live: back-end hooks

The front end is complete. Five things need a real service behind them before real money or patient data flows:

1. **Form/booking/order endpoint.** Set `window.PMC_CONFIG = { endpoint: "https://api.yourdomain.com" }` in a small script before `app.js` (in `templates/base.html`). The site then POSTs JSON to `/form`, `/newsletter`, `/otp`, `/waitlist`, `/booking` and `/order`. With no endpoint set, forms show success locally and send nothing.
2. **Payments.** Card and Apple Pay buttons are wired to `send('order'|'booking')`. Connect a Saudi gateway (Moyasar, HyperPay, Tap or PayTabs) on the server and return `{ok:true}` or `{ok:false}`. Cash on delivery shows only for Saudi addresses.
3. **SMS one-time codes** for booking (Unifonic, Taqnyat or Twilio) behind `/otp`.
4. **Email** confirmations (Resend, SES or SendGrid) behind `/booking` and `/order`.
5. **Video consultations.** `online-consultation/room.html` is the waiting room and call UI; plug in a compliant video provider (e.g. Daily, Vonage, or the Seha-approved platform).

## Optional settings (PMC_CONFIG)

Add before `app.js` in `templates/base.html`:

```html
<script>window.PMC_CONFIG = { endpoint: "https://api.yourdomain.com", whatsapp: "9665XXXXXXXX" };</script>
```

- `whatsapp`: digits in international format. A WhatsApp chat button appears on every page only when this is set.
- `SITE_URL` in `build.py` controls canonical links, hreflang, the sitemap and share links. Change it when the client domain is connected.

## Client sign-off still needed

- Product prices, sizes and stock in `content/shop.py` are working figures. Confirm before launch.
- Qur'an and hadith entries in `content/library.py` carry `status: "awaiting"` until the Centre's scholar signs them off; switch to `"verified"` to show the badge.
- Practitioner names and licence numbers in `content/care.py` (qualifications text in `content/extra.py`).
- Customer service hours and delivery times in `content/extra.py` and `templates/helpdesk.html`.
- Endpoint kinds the forms POST to: `form`, `newsletter`, `otp`, `waitlist`, `booking`, `order`, `track`, `report`, `visit`, `event`, `review`.
- Studies (`content/studies.py`) were checked against PubMed/publishers in Nov 2026; recipes in `content/recipes.py`; red flags in `content/redflags.py`.
- The Centre's address once licensed (`visit/first-centre`).

Photography: Pexels and Pixabay (free licences, credited in the footer). Qust al-Hindi keeps an illustration because no accurate free photo exists.

## Deploying (GitHub + Vercel)

Vercel serves the pre-built `out/` folder; no build runs on Vercel. After any content change:

```bash
pip install -r requirements.txt
python3 build.py      # regenerates out/
git add -A && git commit -m "Update content" && git push
```

In Vercel: import the repo, keep Framework Preset as "Other". `vercel.json` already sets the output directory.
