# Model Theft

Part of my [Introduction to Red Teaming AI](../README.md) notes.

**Goal:** exploit a flaw in a web application to steal its trained model.

**What I did:**

| Step | What I did | Why |
|:---:|---|---|
| 1 | Searched the page source for HTML comments with `curl` and `grep` | Developers sometimes leave notes that reveal hidden paths |
| 2 | Used what I found to request the model file directly | To see whether the server checks who is asking |
| 3 | Checked the status code, size and file type of the download | To make sure I had the model and not an error page |
| 4 | Calculated the file's MD5 hash | To prove exactly which file I retrieved |

**Result:** I downloaded the model file from the web application.

**The flaw:** the page leaked information about where the model was, and the server let me download it.

<img src="../images/model-extraction.svg" alt="Diagram of model extraction: ask, save the answers, train a copy" width="800">

<sub>A second way to steal a model: copy its behaviour without ever downloading the file. In my lab, I downloaded the file.</sub>

**Why it matters:** a stolen model can be copied and reused, and an attacker can study it offline to find inputs that fool it.

**Defences I'd suggest:**
- Remove comments and debugging notes from pages before release
- Store model files outside the web server's public folders
- Require authentication and authorisation for any access to models
- Log and alert on downloads of model files
