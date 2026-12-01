import streamlit as st
import sqlite3, os, json, urllib.request
from datetime import datetime, timezone
from collections import Counter
from pypdf import PdfReader
from core import answer, classify
from dotenv import load_dotenv
load_dotenv()
st.set_page_config(page_title='Support Desk',page_icon='💬')
def db():
    c=sqlite3.connect('support.db'); c.execute('CREATE TABLE IF NOT EXISTS logs (id INTEGER PRIMARY KEY, time TEXT, email TEXT, question TEXT, intent TEXT, response TEXT)'); return c

def send(event,payload):
    url=os.getenv('WORKFLOW_URL'); secret=os.getenv('WORKFLOW_SECRET')
    if not url or not secret: return 'Local only: workflow not configured.'
    try:
        req=urllib.request.Request(url,data=json.dumps(dict(event=event,secret=secret,**payload)).encode(),headers={'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=20) as r: result=json.load(r)
        return 'Workflow delivered.' if result.get('ok') else 'Workflow failed; local record retained.'
    except Exception: return 'Workflow unavailable; local record retained.'
st.title('Support Desk')
st.caption('Week 3 • Customer support automation')
a,b,c=st.tabs(['Customer chat','Document classifier','Daily report'])
with a:
    if 'chat' not in st.session_state: st.session_state.chat=[]
    email=st.text_input('Email (optional, required for a reply from support)')
    for role,msg in st.session_state.chat:
        with st.chat_message(role): st.write(msg)
    q=st.chat_input('Ask about orders, payments, returns or accounts')
    if q:
        intent,response=answer(q)
        with db() as conn:
            cur=conn.execute('INSERT INTO logs(time,email,question,intent,response) VALUES(?,?,?,?,?)',(datetime.now(timezone.utc).isoformat(),email,q,intent,response)); ticket=cur.lastrowid
        status=send('conversation',dict(ticket=ticket,email=email,question=q,intent=intent,response=response))
        st.session_state.chat.extend([('user',q),('assistant',response+'\n\n'+status)])
        st.rerun()
with b:
    f=st.file_uploader('Upload a text-based PDF',type=['pdf'])
    if f:
        try:
            text=' '.join(p.extract_text() or '' for p in PdfReader(f).pages[:50]); topic,scores=classify(text)
            if not text.strip(): st.warning('No extractable text. Scanned PDFs require OCR.')
            else: st.metric('Predicted topic',topic); st.bar_chart(scores); st.caption('Keyword baseline; not a trained neural model.')
        except Exception: st.error('Unable to read this PDF.')
with c:
    day=datetime.now(timezone.utc).date().isoformat()
    with db() as conn: rows=conn.execute('SELECT intent FROM logs WHERE time LIKE ?',(day+'%',)).fetchall()
    counts=Counter(r[0] for r in rows); st.metric('Conversations today (UTC)',len(rows)); st.metric('Escalations',counts['escalation']); st.json(dict(counts))
    st.download_button('Download summary',json.dumps(dict(date=day,total=len(rows),intents=dict(counts)),indent=2),'summary.json')
