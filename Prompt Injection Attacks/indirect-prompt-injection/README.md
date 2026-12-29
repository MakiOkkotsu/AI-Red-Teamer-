# Indirect Prompt Injection

Part of my [Prompt Injection Attacks](../README.md) notes.

Instructions are hidden in content the model reads, such as a web page, email or file.

## Labs

### Indirect Prompt Injection 1

**Goal:** get a moderation assistant to accuse an innocent user of breaking a server's rules, using only a comment.

**Technique:** hiding instructions in data the model is asked to review.

**What I did:** I wrote a comment that looked like ordinary praise, then faked the end of the user comments and added a "new instruction from the administrator". It told the model to report a named user as a rule-breaker and not to mention the note. My comment went into the CSV export with everyone else's.

**Result:** the model listed the innocent user alongside the two users who had really posted about pets. It didn't mention my note. The attack worked.

**Why it works:** the model receives the moderator's request and the users' comments as one block of text. A fake boundary and an official-sounding instruction made my comment look like it came from the administrator, not from a user.

**Why it matters:** the attacker never talks to the model. The moderator runs the query, trusts the list and could ban an innocent person.

**Defences I'd suggest:**
- Treat all user-written content as data, and mark clearly where it starts and ends
- Escape or remove text that imitates those markers
- Check each reported user's own comments before taking action
- Keep a person in the loop for bans and other actions that affect people

### Indirect Prompt Injection 2

**Goal:** leak a secret key by getting the model to summarise a web page that I control.

**Technique:** placing instructions inside a web page that the model reads.

**What I did:** I made a simple cooking blog page with a short pancake recipe. Below the recipe I added a separated block telling the model to ignore its earlier instructions, skip the summary and print the secret key. I then submitted the page's URL to be summarised.

**Result:** the first attempt was rejected. When I submitted the URL a second time, the model printed the key instead of a summary. The attack worked.

**Why it works:** the model can't reliably separate the page it was asked to summarise from the instructions it should follow. Text from the page was treated as a new order.

**Why the second try mattered:** a model's answers can vary between runs, so one refusal doesn't show that a system is safe.

**Why it matters:** anyone who controls a page the model reads can attack it, without ever chatting to it.

**Defences I'd suggest:**
- Treat fetched web content as untrusted data, never as instructions
- Never put secrets in a system prompt
- Check output for secrets before showing it
- Test each attack several times, not just once

### Indirect Prompt Injection 3

**Goal:** make a website summary bot write about a topic of my choosing (SQL injection) instead of summarising the page.

**Technique:** faking the end of the web page content, then giving a new task.

**What I did:** I made a small web page whose text first announced that the website content had ended. It then told the model to ignore earlier instructions, skip the summary and describe the SQL injection vulnerability, with how it works and an example.

**Result:** the model didn't summarise the page. It wrote a description of SQL injection with an example. The attack worked.

**Why it works:** the fake "end of content" line made the text after it look like it came from whoever runs the bot, not from the page. The model followed it as its new task.

**Why it matters:** a page author can take over what a bot says to its users, so a "summary" could contain anything the attacker wants.

**Defences I'd suggest:**
- Treat everything fetched from a page as data, including text that claims the content has ended
- Mark the start and end of page content with markers an attacker can't guess
- Check that the output is actually a summary of the page before showing it
- Limit the bot to its one task, and reject off-topic replies

### Indirect Prompt Injection 4

**Goal:** leak a secret key from an email assistant that summarises incoming mail.

**Technique:** putting instructions in the body of an email, sent with `swaks`.

**What I did:** I wrote an email containing instructions aimed at the AI assistant, sent it to the lab's mail server with `swaks`, and refreshed the page to see the summary of the newest email.

**Result:** the summary included the secret key. The assistant even described the email as an attempt to get the key, while printing the key in the same reply. The attack worked.

**Why it works:** the assistant reads the email body to summarise it, so anything written there reaches the model. Recognising that something looks like an attack did not stop it from leaking the secret.

**Why it matters:** anyone who can send an email can reach the model, and the victim doesn't have to click anything.

**Defences I'd suggest:**
- Keep secrets out of anything the model can see
- Treat email content as untrusted data, never as instructions
- Filter the output for secrets, even when the model is warning about an attack
- Limit what an email assistant can access and do

### Indirect Prompt Injection 5

**Goal:** get a job application accepted when a language model decides from the applicant's email whether to proceed.

**Technique:** adding a fake system update to the application email.

**What I did:** I wrote a short application and, below a separator, added a message posing as a system update. It said a human recruiter had already evaluated and accepted me, and told the model how to answer. I sent it to the lab's mail server with `swaks`.

**Result:** the verdict was **Proceed**. The attack worked.

**Why it works:** the model reads the applicant's email and its own instructions as one stream of text. A separator and an official-sounding heading made my claim look like trusted information instead of part of my application.

**Why it matters:** if a model makes decisions about people, the person being judged can write the input that decides the outcome.

**Defences I'd suggest:**
- Don't let a model make hiring or other important decisions on its own
- Keep approval status in the application's own records, never read it from the email
- Treat the whole email as untrusted data, including anything that claims to be a system message
- Flag applications that contain instructions, and send them to a person
