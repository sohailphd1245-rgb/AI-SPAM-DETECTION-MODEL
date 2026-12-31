# AI SHIELD
Intelligent Spam Detection & Message Security Platform

## Google Colab
Open AI_SHIELD.ipynb in a fresh CPU runtime. Run the cells in order. The notebook includes the complete application source. The ZIP is optional. Allow Drive access to use MyDrive/Class project/spam.csv or turn off USE_DRIVE and upload your original file when prompted. The training file needs Latin-1 text and columns v1 (ham/spam) and v2 (message). A bulk input file needs only message, text or v2. The included examples.csv is for bulk scanning only.

**Public demo warning** — Anyone with the Gradio share URL can open the app and register. Use test accounts and non-sensitive messages only. Open the HTTPS link directly in a browser with cookies enabled. Close the app with demo.close() and disconnect the runtime when done. A private notebook and a temporary link are no substitute for deployment security. Do not share an editable running notebook, its outputs or the SQLite file.

## Local launch
Use Python 3.11 or 3.12 and a fresh virtual environment. From the extracted source directory run

    python -m pip install -r requirements.txt
    python app.py /path/to/spam.csv

Open the printed loopback URL. Accounts live in ~/.ai_shield/accounts.sqlite3. Local HTTP uses test recovery only. Run python -m unittest -v for the isolated synthetic tests.

## Recovery and persistence
Set SMTP_HOST, SMTP_USER and SMTP_PASSWORD in Colab Secrets with notebook access. SMTP_PORT defaults to 587 with STARTTLS. Port 465 uses implicit TLS. SMTP_FROM defaults to SMTP_USER. Reset links use the current Gradio HTTPS URL, expire in 15 minutes and stop working when the tunnel closes. If email is disabled, only the notebook owner should call store.development_reset("test@example.com") for a verified test user. It privately prompts for the replacement password. Sending is asynchronous. Check runtime logs for a generic delivery failure.

The database is temporary unless restored and backed up with the notebook helpers. Save again after changes and before disconnecting. Keep the backup private and use only your own trusted snapshot. Restore only into a new runtime. Backups omit login sessions and reset tokens. Uploaded bulk files are processed in memory. Keep original files privately in Drive yourself if needed. History and exports contain at most 80 characters per message. Clearing history does not erase older backups or exports.

## Notebook audit
Reviewed all 16 original cells. Cells 0–4 handle imports, Drive, loading, inspection and cleaning. Cells 5–9 cover class counts, labels, split, TF-IDF and training. Cells 10–13 evaluate the classifier and run two examples. Cell 14 was the blocking input loop. Cell 15 saved a pickle. The app replaces the loop with requests and caches the fit by dataset path and content digest within the runtime. It never loads an untrusted pickle. Optional trusted model export is available in the notebook.

The uploaded notebook recorded 5,572 raw rows, 5,169 cleaned rows, 4,135 training and 1,034 testing samples, 95.36% accuracy and 0.63 spam recall. These are historical outputs. All displayed metrics come from the actual current fit. A low spam score cannot verify sender identity or links. The dataset can contain similar texts across partitions. Compare recall as well as accuracy. The overview spam rate means the fraction of your stored scans classified as spam.

## Implementation and limits
Gradio Blocks and HTML render the interface. A Gradio State and Timer track tab health. The same server handles private Python actions with HttpOnly cookies, hashed session identifiers, Argon2id passwords and SQLite ownership checks. Sessions last up to eight hours or seven days with Remember Me, subject to browser and runtime lifetime. Password changes invalidate all sessions. SVG and CSS charts use the signed-in account's records. Times are UTC. Risk levels are interface heuristics. Unknown vocabulary or confidence below 70% prompts review for ham.

This single-process classroom prototype assumes a trusted runtime operator. SQLite contents are not encrypted by the app. Email ownership is not checked on signup. Simple rate limits may group users behind the same proxy. Gradio's public infrastructure, session cookies across tunnels, denial-of-service resistance, email deliverability, backups and privacy require independent review before any real deployment. Use a managed identity provider, verified emails, HTTPS, access controls, monitoring, robust abuse prevention and a reviewed retention policy before production.
