from vertexai import init
from vertexai.generative_models import GenerativeModel

init(
    project="gce-dev-483717",
    location="europe-central2"
)

model = GenerativeModel("gemini-2.5-pro")

ticket_example = """
Customer reports that after deploying new version of app, the payment service return 503 error.
"""

prompt = f"""
You are a SWE.
Summarize the customer's ticket into a short technical summary with:
- suspected cause
- affected component
- suggested next step

Ticket {ticket_example}
"""

response = model.generate_content(prompt)

print(response.text)
