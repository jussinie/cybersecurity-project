# Instructions

This is a Django app. It can be installed by following the instructions below. 

Installation instructions (Mac/Linux):
* Clone the repo to your machine
* cd to the cloned repo (cd cybersecurity-project)
* Create and activate virtual environment: 
  * python3 -m venv .venv 
  * source .venv/bin/activate 
* Install dependencies: pip install -r requirements.txt
* In case you want to test the encryption of the email in feedback (flaw 5), create .env with the encryption key with the following command: 
    * python -c "from cryptography.fernet import Fernet; print('FEEDBACK_ENCRYPTION_KEY=' + Fernet.generate_key().decode())" > .env
* Start the server: python mysite/manage.py runserver
* Available users/passwords: 
    * ruth/hr-big-boss
    * bob/squarepants
    * alice/redqueen
* In case you want to open the Django admin portal for flaw 5, create a superuser with: 
    * python mysite/manage.py createsuperuser

Essay.md states the flaws and how they can be fixed. 