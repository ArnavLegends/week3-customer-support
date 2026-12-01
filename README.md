# Support Desk — Week 3
A small customer support prototype. I wanted the chatbot to work even when an external AI service is unavailable, so the first version uses transparent keyword matching and a local SQLite log.

## Run on Windows
```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
## Google integration
Create a Google Sheet with columns Time, Ticket, Email, Question, Intent, Response. Open Extensions > Apps Script, paste workflow.gs, and set script properties SECRET (a long random value), SHEET_ID (from the sheet URL), SUPPORT_EMAIL (your address). Deploy as a web app executing as yourself, with access allowing the Python client to call it. If your organization disallows anonymous access, this integration needs a different authentication setup. Copy the deployment URL and secret into a local .env copied from .env.example. Never commit it. Add a time-driven trigger for dailySummary near the end of the UTC day; Google controls the exact execution time. Test with synthetic customer data only. The app stores logs locally even if the webhook fails; no automatic replay is implemented.

## Assignment mapping and external exercises
The local FAQ has ten intents; to meet the explicit Dialogflow/Botpress requirement, create ten intents using the names, keywords and responses in core.py, add sample utterances and test each in the platform simulator. This is a manual setup, not an exported bot.

For the five-step Make exercise, create a scenario: Google Forms response trigger (or its linked Sheets row trigger), Tools validation, Google Sheets add row to a processed sheet, Gmail send notification, Google Sheets update processed status. Map email and question fields, filter empty questions, and test a synthetic submission. This connects Forms, Sheets and Gmail; use the linked sheet as trigger if Forms is unavailable. The supplied Apps Script is a separate working-design alternative, not a deployed Make scenario.

The PDF classifier is a keyword baseline, not a trained ML model. It reads up to 50 pages and does not perform OCR. The FAQ responses are generic demo policy, not actual business commitments. External integration requires configuration and live testing. This is a local single-user prototype, not a production service.
