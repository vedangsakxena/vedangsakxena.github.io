# vedangsakxena.com

Personal portfolio of Vedang Sakxena, embedded software engineer. Static site hosted on GitHub Pages.

## Structure

- `src/*.html`: page content (edit these)
- `build.py`: adds the shared head, navigation and footer, and writes the pages, `sitemap.xml` and `robots.txt` to the repo root
- `assets/style.css`, `assets/main.js`: shared styles, theme toggle, mobile menu, project filter
- `Vedang_Sakxena_Resume.pdf`: resume linked across the site

Color coding, used on every page:
green = firmware and RTOS, blue = drivers and Linux, violet = on-device AI, amber = wireless, IoT and mobile, pink = research.

## Edit

```bash
python3 build.py
git add -A && git commit -m "Update site" && git push
```

## Custom domain: vedangsakxena.com

1. Buy `vedangsakxena.com` (for example at Cloudflare Registrar) and turn on auto-renew.
2. DNS records:
   - `A` records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` record: `www` -> `vedangsakxena.github.io`
   - On Cloudflare, set these to "DNS only" (gray cloud).
3. Repo Settings > Pages > Custom domain: `vedangsakxena.com` > Save. GitHub adds a `CNAME` file to the repo.
4. Once the certificate is issued, tick "Enforce HTTPS".
