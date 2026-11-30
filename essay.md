LINK: https://github.com/jussinie/cybersecurity-project

Installation instructions to come. 

This project uses the OWASP 2021 list and the recommended flaws from there: 
Django is a pretty secure framework, so these flaws often disable a functionality Django offers. 

## FLAW 1: Broken Access Control
**Exact source link pinpointing flaw 1:**

**Description of flaw:**
Essentially, this flaw enables unauthorized user to see other users data, for example. The app can still check if one user is logged in, but not if this user is allowed to access a particular resource.

The OWASP 2021 list states that 94% of tested applications had some form of broken access control. There are more than half a dozen different vulnerabilities in this class, but one of the most common ones is bypassing access control by modifying the URL. 

How this presents itself in the app is that both Alice and Bob can see each others' feedback, not just their own. 
The flaw is visible on this row: /Users/jussi.niemi/Developer/Jussi/CSB-project/mysite/feedback/views.py#L15. It happens as the app only reads the id of the feedback, but not the owner. The page is visible only for a logged in user, but it doesn't check if it is the correct user. 
**How to fix it:**

## FLAW 2: Security Logging and Monitoring Failures
**Exact source link pinpointing flaw 2:** Line 128 in settings.py

**Description of flaw:**
By default, there is no logging in a default Django project. This means that unless added, there is no way to detect potential breaches. 

**How to fix it:**
We can fix this by setting up the logging so we see what is going on in the application. To fix this flaw, I set up a simple logging in settings.py#L128 that prints the warnings to terminal. This way, if a user tries to log in and enters a wrong password, line is logged for that event. In a production software, these would naturally be stored permanently to a safe place, but for this simple application we just print them to demonstrate the fix. The second place where logging is used is if user tries to access a resource (Feedback) they are not authorized to open. These are not accessible from the UI itself, but the user needs to make a dedicated effort and edit the URL. If they try to fetch the resource, an error is raised and this event is logged in terminal. 

## FLAW 3: Identification and Authentication Failures
**Exact source link pinpointing flaw 3:** 

**Description of flaw:**
In the current state, the app doesn't prevent malicious actor from trying to brute force a (weak) password. It also doesn't protect againt password spraying nor 



**How to fix it:**
The fix is to implement a failure limit, cool-off and eventual account lockout for too many failed attempts. In a real production application, one would want to ensure that it is not possible by the malicious actor to lock out a user and thus create a denial of service situation. We would want to use both username and IP to identify an attack, and also protect against a case where one password is tested against different accounts. MFA would be even stronger alternative for protection. However, as we have an exercise here, we will just go with checking if there are too many attempts on a given username. A custom backend is written to cache the attempts and if there are too many (5), then the user is locked out for 15 minutes or until the dev server is restarted.


(2) Cryptographic Failures, (3) Injection, (4) Identification and Authentication Failures, (5) Security Logging and Monitoring Failures.


### Instructions from the course (to be deleted): ###
Add source link to each flaw if appropriate. Ideally, the link should have the format https://urldomain/repo/file.py#L42 (Line 42 in file.py). The links can be easily obtained by clicking the line numbers in the Github repository file browser. If the flaw involves in omitting some code, then comment-out the code, and provide the link to the beginning of the commented block.
Be specific with your fix. If possible, provide a fix to the problem in the code. The fix should be commented out. If appropriate, add a source link to each fix as well. You can also refer to the screenshots.
We recommend not to write the essay directly to the browser. Instead write (and save) it using your favourite text editor, and then use copy-paste.
Please write the essay carefully and with thought. Other participants in the course will review them and give you feedback. Essays should be written individually and using your own words. Copy-pasting from other sources is not allowed. Copy-pasting text from other sources and pretending it to be your own counts as plagiarism. Plagiarism is not allowed under any circumstances, and will have consequences when caught. See here regarding the usage of LLMs.
