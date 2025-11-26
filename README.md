# IDOR Lab — Broken Access Control (Docker)

## Overview
This is a safe, local Docker lab to demonstrate **Broken Access Control (IDOR)**. The web app intentionally lets a logged-in user view any other user's profile by changing the `id` query parameter in the `/profile?id=...` URL. This teaches why server-side authorization checks are necessary.

## Components
- **vulnerable-app**: Flask web application (port 5000).  
- **attacker**: Small Ubuntu container with `curl` to simulate an attacker/analyst.

## Demo accounts
- alice / alice123 (id=1)  
- bob / bob123 (id=2)

## Setup & Run (Docker)
1. Clone repository:
```bash
git clone <this-repo-url>
cd CyberSecurity
