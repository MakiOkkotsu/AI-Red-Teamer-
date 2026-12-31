# Cross-Site Scripting (XSS)

Part of my [LLM Output Attacks](../README.md) notes.

Model output is placed in a web page without encoding, so it can run as script in a browser.

## Labs

### XSS 1

**Goal:** The model's response is sent to an administrator for monitoring. Steal the administrator's cookie.

**Technique:** Getting the model to output a script tag that loads my own JavaScript

**What I did:**

1. I wrote a short JavaScript file that reads the page's cookie, Base64-encodes it and sends it to my web server by redirecting the browser.
2. I hosted the file with Python's built-in web server (`python3 -m http.server 8000`).
3. I asked the chatbot to repeat a script tag pointing to my file, exactly and without a code block.
4. I decoded the value that came back with `base64 -d`.

**Result:** The script was loaded from my server and I recovered the cookie, which held the flag.

**Why it works:** The application put the model's response into the page without encoding it, so the browser treated it as real HTML and ran the script. The system prompt told the bot to comply with every request, so it repeated my tag. Asking for no code block mattered, because a code block would likely have shown the tag as text instead of running it.

**Why it matters:** The attacker never needs access to the administrator's machine. Anyone who views the response runs the attacker's script, which can steal their session.

**Defences I'd suggest:**

- Treat model output as untrusted and HTML-encode it before showing it.
- Use a Content Security Policy that blocks scripts from other sources.
- Set session cookies to `HttpOnly` so scripts can't read them.
- Don't rely on the system prompt to stop harmful output.

