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


(2) Cryptographic Failures, (3) Injection, (4) Identification and Authentication Failures, (5) Security Logging and Monitoring Failures.


### Instructions from the course (to be deleted): ###
Add source link to each flaw if appropriate. Ideally, the link should have the format https://urldomain/repo/file.py#L42 (Line 42 in file.py). The links can be easily obtained by clicking the line numbers in the Github repository file browser. If the flaw involves in omitting some code, then comment-out the code, and provide the link to the beginning of the commented block.
Be specific with your fix. If possible, provide a fix to the problem in the code. The fix should be commented out. If appropriate, add a source link to each fix as well. You can also refer to the screenshots.
We recommend not to write the essay directly to the browser. Instead write (and save) it using your favourite text editor, and then use copy-paste.
Please write the essay carefully and with thought. Other participants in the course will review them and give you feedback. Essays should be written individually and using your own words. Copy-pasting from other sources is not allowed. Copy-pasting text from other sources and pretending it to be your own counts as plagiarism. Plagiarism is not allowed under any circumstances, and will have consequences when caught. See here regarding the usage of LLMs.
