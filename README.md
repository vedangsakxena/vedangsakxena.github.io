# vedang-portfolio

Static portfolio site: `index.html` plus `Vedang_Sakxena_Resume.pdf`. No build step, no server.

## Go live (GitHub Pages, free)

1. Create a public repo named `vedangsakxena.github.io` on GitHub.
2. Upload or push these files to the `main` branch:
   ```bash
   git init && git add . && git commit -m "Portfolio site"
   git branch -M main
   git remote add origin https://github.com/vedangsakxena/vedangsakxena.github.io.git
   git push -u origin main
   ```
3. In the repo: Settings > Pages > Source: "Deploy from a branch", branch `main`, folder `/ (root)`.
4. After a minute the site is live at `https://vedangsakxena.github.io`.

## Custom domain (optional, about $10 to $15 a year)

1. Buy the domain (for example at Cloudflare Registrar) and turn on auto-renew.
2. In DNS, add a `CNAME` record: `www` -> `vedangsakxena.github.io`, and four `A` records for the apex (`@`):
   `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
   If you use Cloudflare DNS, set these records to "DNS only" (gray cloud).
3. In the repo: Settings > Pages > Custom domain: enter the domain, save, then tick "Enforce HTTPS" once the certificate is issued.

## Edit

- Replace `vedangsakxena` in `index.html` with your GitHub username.
- To update the resume, replace `Vedang_Sakxena_Resume.pdf` with the same file name and push.
- Any push to `main` redeploys automatically.
