#!/bin/bash
# Setup script for Ubuntu 24.04 EC2 Instance: Python, Node.js 20, PM2, Java 17 & Jenkins
set -e

sudo apt-get update -y
sudo apt-get install -y git curl python3 python3-pip python3-venv fontconfig openjdk-17-jre

# Install Node.js 20 LTS & PM2
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt-get install -y nodejs
sudo npm install -g pm2

# Install Jenkins LTS
sudo wget -O /usr/share/keyrings/jenkins-keyring.asc https://pkg.jenkins.io/debian-stable/jenkins.io-2023.key
echo "deb [signed-by=/usr/share/keyrings/jenkins-keyring.asc] https://pkg.jenkins.io/debian-stable binary/" | sudo tee /etc/apt/sources.list.d/jenkins.list > /dev/null
sudo apt-get update -y
sudo apt-get install -y jenkins

# Allow jenkins user passwordless sudo for deployment directory management
echo "jenkins ALL=(ALL) NOPASSWD: ALL" | sudo tee /etc/sudoers.d/jenkins
sudo mkdir -p /var/www/flask-backend /var/www/express-frontend
sudo chown -R jenkins:jenkins /var/www/flask-backend /var/www/express-frontend

sudo systemctl enable jenkins
sudo systemctl start jenkins
echo "Jenkins Initial Admin Password:"
sudo cat /var/lib/jenkins/secrets/initialAdminPassword
