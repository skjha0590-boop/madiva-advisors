# MADIVA ARTHNITI ADVISORS LLP: Website Final Review, Deployment Guide and Checklist

Status: **built, tested, NOT published.** Nothing has been uploaded anywhere. Publication happens only after your approval.

## 1. Quality-control result (what was checked)

| # | Check | Result |
|---|---|---|
| 1 | Mobile layout at 320, 360, 390, 414, 768, 1024, 1366 px, all 14 pages, menu open and closed | No horizontal scroll, no clipped logo card, text or buttons. Menu now scrolls on short phones and sits above the call bar |
| 2 | Logo | Your cream circular logo is used unchanged, fixed 1:1 proportion, supplied wallpapers used as supplied |
| 3 | Legal name | Every occurrence on all pages, titles, descriptions and the contact card is exactly MADIVA ARTHNITI ADVISORS LLP (automated scan, zero variants). No TM symbol |
| 4 | Contact details | One phone (8961381535), one email, one LLPIN (ACE-8422), one GSTIN (19AAUFJ0829Q1ZE), address tokens checked on About, Contact and Profile pages. No other numbers, emails or PAN-like strings anywhere |
| 5 | Private identifiers | PAN, DPIN, Udyam and trade licence numbers are NOT on any page (automated scan) |
| 6 | Links | 13 internal links per page verified on desktop and mobile; every tel:, mailto: and WhatsApp link matches your number and email exactly; no broken file or anchor links |
| 7 | Contact form | Validation (name, 10-digit mobile, email, PAN/Aadhaar blocked), spam trap, WhatsApp fallback and the free email route were tested |
| 8 | QR | Profile QR is generated from the real address at deployment; its decoded content is compared with the profile page URL by script |
| 9 | Pages | All 13 pages screenshotted at desktop, tablet and mobile (folder Screenshots) |

Tools in the ZIP: `tools/qc_static.py`, `tools/browser_tests.py` (14 of 14 passed), `tools/verify_live.py`.

Not testable here: the Google Map (the review sandbox has no internet, so the map frame is blank in screenshots and will load live) and the real GitHub address (which only exists after you deploy).

## 2. Free hosting: GitHub Pages and its limits

Source: GitHub Docs, GitHub Pages limits.

- Cost: free on a GitHub Free account, **for public repositories only** (private-repository Pages needs a paid plan). Everything in the repository is therefore publicly viewable. It contains no PAN, bank details or client data.
- Size: published site up to 1 GB (this site is about 1 MB). Soft bandwidth limit 100 GB a month.
- Static files only: no PHP or database. The site is built for this.
- Allowed use: GitHub does not allow Pages as a free host for an online business that mainly facilitates commercial transactions. An information site for a consultancy with no online payment is the normal use. Do not add payment collection.
- Address format: `https://YOUR-GITHUB-USERNAME.github.io/madiva-advisors/`. A custom domain such as madiva.in would cost money and is not used.

## 3. How the contact form works with no paid subscription

Two free routes, both built in:

1. **Web3Forms free plan (recommended).** The free plan allows 250 submissions a month and, per its pricing page, needs no sign-up or card. You enter the firm email at web3forms.com, an access key is emailed to you, and you paste it into `dist/assets/config.js` (`WEB3FORMS_KEY`). Each enquiry is then emailed to that address. After 250 in a month it stops accepting until next month. File attachments and some extras are paid features and are not used. The key is visible in the page source by design; it can only send enquiries to your own email.
2. **WhatsApp fallback (works today, no setup).** If no key is set, the Send button opens WhatsApp to 8961381535 with the enquiry already typed; the visitor presses Send there.

Visitor protections: field validation, hidden spam trap, block on PAN/Aadhaar-looking text, and a notice not to enter passwords or bank details.

## 4. Step-by-step deployment (about 15 minutes, all free)

1. **Account.** Go to github.com, choose Sign up, use your email, verify it, and stay on the **Free** plan. Note your username.
2. **Repository.** Click New repository. Name: `madiva-advisors` (lower case). Visibility: **Public**. Leave "Add a README" unticked. Click Create repository.
3. **Upload the files.** Unzip `MADIVA_Website_Source.zip` on your computer. In the new repository click "uploading an existing file". Drag in the folders `dist`, `src`, `tools`, `docs` and the file `README.md` (select the folders themselves). Click Commit changes.
4. **Add the publishing workflow** (hidden folders do not upload reliably, so create it in the browser). Click Add file, Create new file. In the name box type `.github/workflows/pages.yml` (typing the slashes creates the folders). Paste the text from the file `.github/workflows/pages.yml` in the ZIP (also in section 7 below). Click Commit changes.
5. **Turn on Pages.** Repository Settings, Pages, Build and deployment, Source: **GitHub Actions**.
6. **Run it.** Open the Actions tab, choose "Deploy to GitHub Pages", click Run workflow. Wait for the green tick (1 to 3 minutes). The live address appears in the run and in Settings, Pages. The workflow builds the site with your real address, so canonical links, the sitemap and the QR image are correct without editing anything.
7. **Contact-form key.** Do section 3, route 1. On GitHub open `dist/assets/config.js`, click the pencil, paste the key, commit. It redeploys automatically.
8. **Office hours.** Open `src/content.py`, find `hours=`, replace the bracketed text with the real hours, commit. It redeploys automatically.
9. **Verify** (section 5).

## 5. QR code: check after deployment

The QR must open `https://YOUR-USERNAME.github.io/madiva-advisors/profile.html`.

1. Open `.../qr.html` on the live site and also download `.../assets/profile-qr.png`.
2. Scan with two different phones. It must open the Company Profile page with the logo, LLPIN, GSTIN, address, Call, WhatsApp, Directions, Save Contact and the PDF.
3. Optional script check (Python 3, `pip install zxing-cpp pillow`): `python3 tools/verify_live.py https://YOUR-USERNAME.github.io/madiva-advisors`. It tests every page, your details, the placeholders and decodes the QR.
4. **Print the QR only after you accept the address as permanent.** If you later change address, old printed QR codes stop working.

## 6. Placeholders (all of them)

| Placeholder | Where | What to do |
|---|---|---|
| GitHub USERNAME | Appears nowhere in the shipped files | Filled automatically by the workflow from your account and repository name |
| Office hours: [Office hours - to be confirmed] | Contact page, `src/content.py` | Replace with real hours (step 8) |
| Contact-form key | `dist/assets/config.js`, `WEB3FORMS_KEY` (empty) | Paste the free key (step 7); until then WhatsApp fallback is used |
| Anand Kumar Jha designation: [Designation to be confirmed] | About page, `src/content.py` | Tell me the designation |
| Google Map pin | Contact page | The map shows the Boral, Kolkata 700154 area; the Open in Google Maps link searches your address text. For an exact pin, open your office in Google Maps, choose Share, Embed a map, and give me the link |
| Official domain email | Everywhere | Gmail address is used as provided; a domain email is not free |
| Google Search Console | Not added | Optional and free, after deployment |

## 7. Workflow file (paste in step 4)

```
name: Deploy to GitHub Pages
on:
  push: {branches: [main]}
  workflow_dispatch:
permissions: {contents: read, pages: write, id-token: write}
concurrency: {group: pages, cancel-in-progress: true}
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment: {name: github-pages, url: "${{ steps.d.outputs.page_url }}"}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: '3.12'}
      - run: pip install "qrcode[pil]"
      - name: Build with the real site address
        run: SITE_URL="https://${{ github.repository_owner }}.github.io/${{ github.event.repository.name }}" python src/build.py
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with: {path: dist}
      - id: d
        uses: actions/deploy-pages@v4
```

## 8. Details requiring your confirmation

1. **Registered office wording.** The website shows: 3rd Floor, Flat No. 3D, Block 1, BSA Nagar Housing Complex Phase 1, Holding No. 366, Malipara, Santanu Bastralay, Boral, Kolkata - 700154, West Bengal (as given earlier for your bills). Your Corporate Profile PDF shows: Block 1, BSA Nagar, Phase 1, Holding No. 366, Boral, South 24 Parganas, Kolkata 700154. Please say which wording to publish; I have not altered either.
2. **Phone.** 8961381535 is used for Call and WhatsApp. Confirm it is also the WhatsApp number.
3. **Email.** skjha0590@gmail.com is shown publicly. Confirm, or provide another.
4. **Anand Kumar Jha.** Designation, and whether "20 years of experience in taxation, accounts and compliance" is the wording you want.
5. **Statistics** (500+, 100, 75+, 50+, 21+, 6) are copied from your Corporate Profile PDF as round figures with an "approximate" note. Confirm they may be public.
6. **Private identifiers.** PAN, DPINs, Udyam and trade licence are excluded from the website. Confirm that stays so (your PDF, which is downloadable from the Company Profile page, does print PAN, DPINs, Udyam and the trade licence number; **remove them from the PDF before publishing if you do not want them public**).
7. **"Formerly known as JHA TAX CONSULTANT LLP"** appears on the site. Confirm.
8. **Service wording** was drafted from standard practice and your profile. Please read the seven service pages as the tax professional, especially: Class 3 DSC, XBRL support, GSTR-9C wording, Income-tax Act 2025 references, and the statements that audit reports are signed only by a practising Chartered Accountant.
9. **Trademark symbol.** The name is shown without a TM symbol. Confirm if you want it.
10. **Office hours** (placeholder).
11. **Public repository.** Confirm you accept that the repository contents are public on the free plan.

## 9. Final pre-publication checklist

- [ ] You have reviewed all screenshots and the preview ZIP and approved in writing
- [ ] Items 1 to 11 in section 8 answered
- [ ] Office hours replaced; Anand's designation set
- [ ] Contact-form key obtained and pasted; test enquiry received in your inbox
- [ ] PDF profile checked: PAN, DPIN, Udyam, trade licence removed if not meant to be public
- [ ] GitHub account on Free plan; repository Public; no payment method added
- [ ] Workflow run shows a green tick
- [ ] Live site opens on a phone and a computer; all menu and service links work
- [ ] Tap-to-call dials 8961381535; WhatsApp opens the right chat; email opens a draft to the right address
- [ ] Google Map loads and pin is correct
- [ ] `verify_live.py` reports all checks passed (optional)
- [ ] QR scanned on two phones and opens the Company Profile page
- [ ] QR printed only after the address is accepted as permanent
- [ ] Nothing purchased: no domain, hosting, plugin, theme or subscription

Sources: GitHub Docs (GitHub Pages limits; what is GitHub Pages); Web3Forms pricing page. Limits can change; re-check before relying on them.
