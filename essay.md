LINK: https://github.com/jussinie/cybersecurity-project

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

This project uses the OWASP 2021 list and the recommended flaws from the course page: (1) Broken Access Control (flaw 1), (2) Cryptographic Failures (flaw 5), (3) Injection (flaw 4), (4) Identification and Authentication Failures (flaw 3), (5) Security Logging and Monitoring Failures (flaw 2). Django is a pretty secure framework by design, so some of these flaws disable or bypass a functionality Django offers, instead of patching something that's missing. The injection is one example of this. 

## FLAW 1: Broken Access Control
**Exact source link pinpointing flaw 1:** https://github.com/jussinie/cybersecurity-project/blob/0fb4d5c361f7d9174df97a62e69edc84dc9a5911/mysite/feedback/views.py#L42

**Description of flaw:**
This flaw enables unauthorized user to see other users data. The app checks if a user is logged in, but not if this user is allowed to access a particular resource (feedback.owner == request.user). The OWASP 2021 list states that 94% of tested applications had some form of broken access control. There are more than half a dozen different vulnerabilities in this class, but one of the most common ones is bypassing access control by modifying the URL. This means that even though the feedback is not visible for the user in their own feedback view, they can manipulate the url and directly navigate to other user's feedback by changing the feedback number. 

**How to fix it:**
The fix is to ensure that as the piece of feedback is being fetched, the app also checks that the person requesting the resource is also the owner of it (feedback.owner != request.user). If an unauthorized user tries to access the feedback, 404 (not found) error instead of 403 (forbidden) is given. This is desired to not let the requester know that the resource actually exists. This fix is linked to the flaw 2 and its fix, as in it we also log this attempt to access unauthorized data. The flaws and fixes were applied separately.  

## FLAW 2: Security Logging and Monitoring Failures
**Exact source link pinpointing flaw 2:** https://github.com/jussinie/cybersecurity-project/blob/0fb4d5c361f7d9174df97a62e69edc84dc9a5911/mysite/feedback/views.py#L42 
https://github.com/jussinie/cybersecurity-project/blob/0fb4d5c361f7d9174df97a62e69edc84dc9a5911/mysite/feedback/views.py#L56
https://github.com/jussinie/cybersecurity-project/blob/0fb4d5c361f7d9174df97a62e69edc84dc9a5911/mysite/mysite/settings.py#L132

**Description of flaw:**
By default, there is no logging in a default Django project. This means that unless added, there is no way to detect potential breaches or basically anything about how the app is being used, for that matter. This flaw prevents us from seeing the attempts to access unauthorized data and brute force attacks, that are demonstrated and fixed in flaws 1 and 3. Without this visibility, it would be impossible for the admins to understand what is happening. This monitoring could be built with other tools than Django. 

**How to fix it:**
We can fix the flaw by setting up the logging to see what is going on in the application. Enabling it is a simple settings change, but what gets logged and when is for the developer to decide. I decided to print the warnings to terminal. This way, if a user tries to log in and enters a wrong password, line is logged for that event. In a production software, these would naturally be stored permanently to a safe place, but for this simple application we just print them to demonstrate the fix. The second place where logging is used is in relation to flaw 1: if a user tries to fetch unauthorized resource, an error is raised and this event is logged in terminal. 

## FLAW 3: Identification and Authentication Failures
**Exact source link pinpointing flaw 3:** https://github.com/jussinie/cybersecurity-project/blob/0fb4d5c361f7d9174df97a62e69edc84dc9a5911/mysite/mysite/settings.py#L148

**Description of flaw:**
In the current state, and by default in Django starter app, there's nothing to prevent malicious actor from trying to brute force a (weak) password. It is possible to do dictionary attacks against username, as there is no limit on how many failed login attempts a user can do before Django throttles the attempts or locks the account out. As the ModelBackend doesn't provide this, a custom backend is needed. 

**How to fix it:**
The fix is to implement a failure limit and eventual account lockout for too many failed attempts through LockoutBackend in backends.py and settings.py. As this is an exercise, we will just check if there are too many attempts on a given username. A custom backend caches the attempts and if there are too many (3), then the user is locked out for 10 minutes or until the dev server is restarted. In a real production application, one would want to avoid the potential denial of service attack by using both username and IP to identify an attack, and also protect against a case where one password is tested against different accounts. MFA would be even stronger alternative for protection against these threats. 

## FLAW 4: Injection
**Exact source link pinpointing flaw 4:** https://github.com/jussinie/cybersecurity-project/blob/d8f5e281903ec3e74cad8ed8a1320f69877c2326/mysite/feedback/views.py#L23

**Description of flaw:**
There are situations, where the developer might want to bypass the defaults and write their own SQL queries. In this case, filtering using the contents of either title or content field require some custom logic. For this, a raw query was written where we select the fields that match. 
Because the developer made a mistake in their query and did not escape the {field}, there is now a flaw that malicious actor can take advantage of. Even though it is not possible to use the UI, the attacker can submit the exploit through the url parameters. By using url "http://localhost:8000/home?field=1=1 OR ''&query=", they can execute the injection and see all the feedback in the database, not just their own. 

**How to fix it:**
As was mentioned in the beginning of this report, Django is a secure framework by design. For example, all the normal database queries are constructed using query parametrization. This means that the parameters are escaped by the database driver, as they are user-provided and could hence be unsafe or even malicious in their intent. To keep the custom logic working, the fix is to have an allowlist for the parameter values that are accepted. The app now checks if the provided field value is either "title" or "content", which are the values selectable in the UI. If something else is provided through URL, the query defaults to title. 

## FLAW 5: Cryptographic Failures
**Exact source link pinpointing flaw 5:** https://github.com/jussinie/cybersecurity-project/blob/d8f5e281903ec3e74cad8ed8a1320f69877c2326/mysite/feedback/views.py#L73
https://github.com/jussinie/cybersecurity-project/blob/0fb4d5c361f7d9174df97a62e69edc84dc9a5911/mysite/mysite/settings.py#L150

**Description of flaw:**
Like the OWASP guide states, the focus in this category is "on failures related to cryptography (or lack thereof)". The data that the application uses needs appropriate protection, especially when operating with Personally Identifiable Information (PII). In this case, the email of the person who sent feedback is encoded in Base64 and stored in the database. This is encoding, and not encryption, and even though it obfuscates the email, if the database is leaked, all the emails can be very easily decoded and feedback connected to the person who gave it. 

**How to fix it:**
The fix is to change the encoding to a proper encryption. Fernet from Python's cryptography library is used to encrypt the emails, as it provides authenticated symmetric encryption. The feedback encryption key is stored in .env, and ensures that if the database was compromised, the email addresses can't be read without it. In the code, the fix is applied by just changing the encoding to encryption. It is imperative to keep the key out of version control, but available to the tool admins, so they are able to decrypt the email addresses when needed. 
