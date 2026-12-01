import re
from collections import Counter
FAQ = {
'order status': ('track order shipping delivery status', 'Check the tracking link in your order confirmation email. If it is missing, contact support.'),
'return': ('return exchange damaged', 'Contact support with your order number to request a return or exchange.'),
'refund': ('refund money reimbursement', 'Refund timing depends on your payment provider. Contact support for a specific update.'),
'payment': ('payment card upi charged billing', 'Check your payment confirmation. Do not share card details with support.'),
'password': ('password reset login locked', 'Use the Forgot Password option on the sign-in page.'),
'account': ('account profile email change', 'Open your account settings to update your profile.'),
'cancel': ('cancel cancellation', 'Contact support with your order number to check cancellation eligibility.'),
'contact': ('contact human agent support phone', 'Use the escalation option to send your question to the support team.'),
'product': ('product stock availability item', 'Check the product listing for current availability.'),
'greeting': ('hello hi hey greetings', 'Hi! How can I help you today?')}
TOPICS={'Finance':'invoice payment balance tax revenue budget financial', 'Technology':'software computer algorithm network python system data', 'Education':'student school university exam course learning teacher', 'Healthcare':'patient hospital medical treatment health diagnosis', 'Legal':'contract agreement court law clause legal liability'}
def words(s): return set(re.findall(r'[a-z]+',s.lower()))
def answer(s):
    w=words(s); scores=[(len(w & words(k)),name,response) for name,(k,response) in FAQ.items()]; scores.sort(reverse=True)
    if not scores[0][0] or scores[0][0]==scores[1][0]: return 'escalation','I could not confidently match your question. Please send it to the support team.'
    return scores[0][1],scores[0][2]
def classify(s):
    w=words(s); scores={k:len(w & words(v)) for k,v in TOPICS.items()}; best=max(scores,key=scores.get)
    return (best if scores[best] and list(scores.values()).count(scores[best])==1 else 'Unclassified'),scores
