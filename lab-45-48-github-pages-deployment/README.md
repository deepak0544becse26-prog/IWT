# Lab 45-48: GitHub Pages Deployment

**Course Outcome:** CO6  
**Objective:** Deploy a tested and optimized static website on GitHub Pages (`deepak0544becse26-prog/IWT`).

## Deployment Configuration Included
- Root `index.html` serving as the live GitHub Pages landing portal for all 24 lab practicals
- `.nojekyll` at repository root to ensure static assets are served without Jekyll filtering
- `.github/workflows/deploy-pages.yml` for automated GitHub Pages deployment on pushes to `main`

## Enabling GitHub Pages (One-Time Repo Setting)
1. Push the `main` branch to `https://github.com/deepak0544becse26-prog/IWT`.
2. Open **Settings &rarr; Pages** on GitHub and set **Build and deployment &rarr; Source** to **GitHub Actions** (or **Deploy from a branch** &rarr; `main` / `/ (root)`).
3. Access the live site at `https://deepak0544becse26-prog.github.io/IWT/`.
