# SonarQube Demo — Python Project

A deliberately flawed, small Python application for classroom SonarQube demonstrations.

> **Warning:** This repository contains intentionally insecure examples. Run only in a local lab with dummy data. Do not expose it to the internet, use real credentials, or reuse insecure patterns in production.

## Project structure

```text
sonarqube-demo/
├── app.py
├── auth.py
├── database.py
├── utils.py
├── requirements.txt
├── sonar-project.properties
├── .gitignore
└── README.md
```

## Run locally

Requires Python 3.10+.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python app.py
```

The sample app uses SQLite and creates a local `demo.db`. Use only sample data.

## SonarQube scan

1. Start your SonarQube server.
2. Install/configure SonarScanner CLI on the scan machine.
3. Generate a project token in SonarQube.
4. From the repository root, run:

```bash
sonar-scanner -Dsonar.token=YOUR_SONAR_TOKEN
```

Project key and source settings are in `sonar-project.properties`. Do not commit tokens. In Jenkins, store the token in Jenkins Credentials and inject it into the scan step.

Ensure the Python analyzer is available on the SonarQube server. Results depend on your SonarQube version and quality profile.

## Intentional findings

| File | Example issue | Discussion |
|---|---|---|
| `app.py` | Debug output, unused variable, broad exception handling | Code smells and maintainability |
| `database.py` | SQL built with string formatting/concatenation | SQL injection |
| `auth.py` | MD5 hashing, fixed secret, plaintext password comparison | Weak cryptography and hardcoded secret |
| `utils.py` | Duplicate logic, nested conditions | Duplication and complexity |

Some findings may appear as Security Hotspots rather than confirmed Vulnerabilities. Exact rules and issue counts depend on the installed analyzer/version.

## Classroom exercise

1. Run a scan and open the Issues tab.
2. Filter by Bugs, Vulnerabilities, Code Smells, and Security Hotspots.
3. Open each issue and inspect the highlighted line.
4. Fix one issue at a time and commit the changes.
5. Scan again and compare the results.

This project is intentionally vulnerable training code, not a real application. Do not deploy it or connect it to a production database.
