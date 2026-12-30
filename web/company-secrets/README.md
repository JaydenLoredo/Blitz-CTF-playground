# Company Secrets

A Dockerized Flask Web Exploitation CTF Challenge

---

## Overview 
Company secrets is a **beginner friendly** web exploitation built with Flask and Docker. It introduces players to Server Side Template Injection (SSTI) through a financial corporate portal.

Players must investigate the company's internal systems, uncover exposed information, and identify a vulnerability in the executive dashboard to retrieve the challenge flag.

# Challenge Description
An employee onboarding archive might contain more information than it should. As for the CEO, their executive dashboard has recently been upgraded with a personalization feature. The company’s internal systems aren’t what they seem, and so are the archived records within the executive’s dashboard. 

Don’t ask how i got one of the employee’s credentials, this might help you
username: ren
password: mosaic-glacier-glacier-cedar-70

## Setup
### 1. Clone the repository
    git clone https://github.com/JaydenLoredo/company-secrets-ctf.git
    cd company-secrets-ctf
### 2. Create your environment file from the example:
    cp .env.example .env
### 3. Configure environment variables in .env with your own local values.

Open the '.env' file and configure the following variables:

```env
SECRET_KEY=replace-with-a-random-secret-key
REAL_CTF_FLAG=flag{your_local_test_flag}
CEO_USERNAME=executive_admin
CEO_PASSWORD=replace-with-your-own-password
```

Replace placeholder values with your own local configuration


### 4. Build and start the application
    docker compose up --build
### 5. Open the challenge in your browser:
    http://127.0.0.1:5000


**NOTE: This is designed to run on an isolated challenge environment and shouldn't be deployed as a production application.**
