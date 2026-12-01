// Deploy as a web app running as the owner. Set script properties SECRET, SHEET_ID, SUPPORT_EMAIL.
function doPost(e) {
  const p=PropertiesService.getScriptProperties();
  try {
    const d=JSON.parse(e.postData.contents);
    if (!p.getProperty('SECRET') || d.secret!==p.getProperty('SECRET') || d.event!=='conversation') throw Error('Unauthorized');
    const s=SpreadsheetApp.openById(p.getProperty('SHEET_ID')).getSheets()[0];
    const safe=v=>String(v??'').replace(/^[=+\-@]/,"'$&");
    s.appendRow([new Date(),safe(d.ticket),safe(d.email),safe(d.question),safe(d.intent),safe(d.response)]);
    if(d.intent==='escalation') MailApp.sendEmail(p.getProperty('SUPPORT_EMAIL'),'Support escalation '+d.ticket,'Customer: '+d.email+'\nQuestion: '+d.question);
    return ContentService.createTextOutput(JSON.stringify({ok:true})).setMimeType(ContentService.MimeType.JSON);
  } catch(err) {return ContentService.createTextOutput(JSON.stringify({ok:false})).setMimeType(ContentService.MimeType.JSON);}
}
function dailySummary(){
 const p=PropertiesService.getScriptProperties(); const rows=SpreadsheetApp.openById(p.getProperty('SHEET_ID')).getSheets()[0].getDataRange().getValues();
 const today=Utilities.formatDate(new Date(),'UTC','yyyy-MM-dd'); const matching=rows.filter(r=>r[0] instanceof Date && Utilities.formatDate(r[0],'UTC','yyyy-MM-dd')===today);
 MailApp.sendEmail(p.getProperty('SUPPORT_EMAIL'),'Daily support summary '+today,'Conversations: '+matching.length+'\nEscalations: '+matching.filter(r=>r[4]==='escalation').length);
}
