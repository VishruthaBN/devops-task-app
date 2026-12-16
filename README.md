# DevOps Task Manager — Secure Multi-Stage CI/CD Pipeline (Zero Docker)

A lightweight, cloud-native DevOps project implementing an end-to-end automated CI/CD pipeline for a Python Flask web application without requiring Docker on your local machine.

## DevOps Tools Integrated (5+ Tools)
1. **Git & GitHub** — Source Code Management (SCM)
2. **GitHub Actions** — Multi-stage CI/CD pipeline automation
3. **Flake8 & Bandit** — Static code analysis & automated security scanning
4. **Pytest** — Automated unit testing
5. **Render** — Cloud PaaS production deployment (native Python runtime, no Docker)
6. **UptimeRobot & Discord/Slack** — Continuous uptime monitoring & real-time alerts

---

## Step-by-Step Setup Guide

### 1. Run & Test Locally (Optional)
```bash
pip install -r requirements.txt
pytest -v
flake8 app.py test_app.py --max-line-length=100
bandit -r app.py
python app.py
```
Open `http://127.0.0.1:5000` in your browser to preview the app.

### 2. Push to GitHub
1. Create a new **public** repository named `devops-task-app` on [GitHub](https://github.com).
2. Inside the unzipped `devops-task-app` folder, run:
```bash
git init
git add .
git commit -m "Initial commit: Flask app with multi-stage CI/CD pipeline"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/devops-task-app.git
git push -u origin main
```
*(Note: The first workflow run will pass Stages 1 and 2, and Stage 3 will fail until you add the Render secret in Step 5—this is expected.)*

### 3. Deploy to Render (Free Tier, No Docker)
1. Sign in to [render.com](https://render.com) with GitHub.
2. Click **New +** -> **Web Service** -> select `devops-task-app`.
3. Configure:
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** Free
4. Click **Deploy Web Service** and wait until status is **Live**.
5. Go to **Settings** on Render:
   - Set **Auto-Deploy** to **No** (so deployments only happen when CI tests pass).
   - Copy the **Deploy Hook** URL.

### 4. Create a Notification Webhook (Discord or Slack)
- **Discord:** Server Settings -> Integrations -> Webhooks -> New Webhook -> Copy Webhook URL.
- **Slack:** Go to `api.slack.com/apps` -> Create App -> Incoming Webhooks -> Add New Webhook -> Copy URL.

### 5. Add GitHub Repository Secrets
In your GitHub repository, go to **Settings -> Secrets and variables -> Actions -> New repository secret** and add:
- `RENDER_DEPLOY_HOOK`: Your Render Deploy Hook URL
- `NOTIFY_WEBHOOK`: Your Discord or Slack Webhook URL

### 6. Trigger the Full Pipeline
Push any small change (or re-run the workflow in the GitHub **Actions** tab):
- Stage 1 (`lint-and-security`) -> Green
- Stage 2 (`test`) -> Green
- Stage 3 (`deploy`) -> Triggers Render deployment
- Stage 4 (`notify`) -> Sends alert to Discord/Slack

### 7. Configure Uptime Monitoring
1. Sign up for free at [uptimerobot.com](https://uptimerobot.com).
2. Click **Add New Monitor**:
   - **Monitor Type:** HTTP(s)
   - **Friendly Name:** DevOps Task Manager
   - **URL:** `https://<your-render-app>.onrender.com/health`
   - **Interval:** Every 5 minutes
3. Click **Create Monitor**.

---

## Live Viva Demo Script
1. Open four tabs side by side: Live Render App, GitHub Actions, UptimeRobot Dashboard, and Discord/Slack.
2. Edit `<h1>DevOps Task Manager</h1>` in `templates/index.html` to `<h1>DevOps Task Manager v2</h1>`.
3. Run:
   ```bash
   git add .
   git commit -m "Update title to v2"
   git push origin main
   ```
4. Show the examiner all 4 stages executing in GitHub Actions, the live notification in Discord/Slack, and the updated live website on Render.
