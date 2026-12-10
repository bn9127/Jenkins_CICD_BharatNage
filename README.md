# Jenkins CI/CD Pipeline — Flask Backend & Express Frontend on AWS EC2

**Student Name:** Bharat Nage  
**EC2 Public IP:** `13.239.142.75` (`ap-southeast-2`)  
**Flask Backend GitHub Repository:** https://github.com/bn9127/flask-backend-cicd  
**Express Frontend GitHub Repository:** https://github.com/bn9127/express-frontend-cicd  

---

## Architecture Overview

```text
GitHub Push (main)
       │
       ▼ (GitHub Webhook -> http://13.239.142.75:8080/github-webhook/)
┌─────────────────────────────────────────────────────────────┐
│                    AWS EC2 Instance (Ubuntu 24.04)          │
│                                                             │
│  ┌──────────────────────┐       ┌────────────────────────┐  │
│  │  Jenkins Server      │       │  PM2 Process Manager   │  │
│  │  (Port 8080)         │──────▶│  • flask-backend:5000  │  │
│  │  • Pipeline 1: Flask │       │  • express-frontend:3000│ │
│  │  • Pipeline 2: Express│      └────────────────────────┘  │
│  └──────────────────────┘                 ▲                 │
└───────────────────────────────────────────┼─────────────────┘
                                            │
                               Public Users (:3000 & :5000)
```

---

## Folder Structure

```text
Jenkins_CICD_BharatNage/
├── flask-backend/
│   ├── app.py
│   ├── Jenkinsfile
│   ├── requirements.txt
│   ├── submissions.json
│   └── tests/test_app.py
├── express-frontend/
│   ├── Jenkinsfile
│   ├── package.json
│   ├── public/index.html
│   ├── server.js
│   └── tests/test_server.js
├── scripts/
│   └── setup_ec2_jenkins.sh
├── screenshots/
│   ├── 1_ec2_pm2_running_apps.png
│   ├── 2_jenkins_flask_pipeline_logs.png
│   └── 3_jenkins_express_pipeline_logs.png
├── Jenkins_CICD_BharatNage_Documentation.docx
├── .gitignore
└── README.md
```

---

## Step-by-Step Deployment & CI/CD Setup

### 1. Provision EC2 & Install Dependencies
1. Launch an Ubuntu 24.04 EC2 instance (`t3.micro` / `t3.small`) with Security Group inbound ports:
   - `22` (SSH)
   - `3000` (Express Frontend)
   - `5000` (Flask Backend)
   - `8080` (Jenkins Web UI & GitHub Webhooks)
2. Run `scripts/setup_ec2_jenkins.sh` on the EC2 instance to install Python 3, Node.js 20, PM2, OpenJDK 17, and Jenkins.

### 2. Configure Jenkins & Plugins
1. Open `http://13.239.142.75:8080` and unlock Jenkins using `/var/lib/jenkins/secrets/initialAdminPassword`.
2. Install **Git**, **Pipeline**, **GitHub Integration**, and **NodeJS** plugins.
3. Create two Pipeline jobs:
   - `flask-backend-pipeline` -> Pipeline script from SCM (`https://github.com/bn9127/flask-backend-cicd`, script path `Jenkinsfile`)
   - `express-frontend-pipeline` -> Pipeline script from SCM (`https://github.com/bn9127/express-frontend-cicd`, script path `Jenkinsfile`)

### 3. Configure GitHub Webhooks
In both GitHub repositories (`Settings -> Webhooks -> Add webhook`):
- **Payload URL:** `http://13.239.142.75:8080/github-webhook/`
- **Content type:** `application/json`
- **Trigger:** Just the `push` event.
