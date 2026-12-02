# Security

- This repository is a **demo**: all records are fictional and stored only in the browser. Do not enter real patient data.
- **Never commit signing keys** (`*.pem`, `*.der`, `*.p12`, `*.jks`, `keystore.properties`). They are excluded in `.gitignore`. Store them in a password manager or GitHub Actions secrets.
- ERPNext API credentials entered in the app are kept in the browser's local storage only. Use a test site and a restricted API user.
- To report a vulnerability, contact the repository owners privately rather than opening a public issue.
