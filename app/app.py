from pathlib import Path
import os, sqlite3
from datetime import datetime, timezone
from flask import Flask, render_template, request
BASE=Path(__file__).resolve().parent.parent
DB=BASE/'data'/'attendance.db'
app=Flask(__name__)
def db():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
def allowed(ip):
    raw=os.getenv('ALLOWED_NETWORK_IPS','').strip()
    return not raw or ip in {x.strip() for x in raw.split(',') if x.strip()}
@app.route('/',methods=['GET','POST'])
def index():
    if request.method=='POST':
        phone=request.form.get('phone','').strip(); ip=request.remote_addr or 'unknown'
        if not phone: return render_template('index.html',error='Please enter your phone number.')
        if not allowed(ip): return render_template('index.html',error='Attendance is available only from the approved institute network.')
        c=db(); s=c.execute('SELECT * FROM students WHERE phone=? AND active=1',(phone,)).fetchone()
        if not s: c.close(); return render_template('index.html',error='This phone number is not registered.')
        today=datetime.now(timezone.utc).date().isoformat()
        old=c.execute('SELECT * FROM attendance WHERE student_id=? AND attendance_date=?',(s['id'],today)).fetchone()
        if old: c.close(); return render_template('success.html',student=s,marked_at=old['marked_at'],already=True)
        now=datetime.now(timezone.utc).isoformat(timespec='seconds')
        c.execute('INSERT INTO attendance(student_id,attendance_date,marked_at,client_ip,status) VALUES(?,?,?,?,?)',(s['id'],today,now,ip,'PRESENT')); c.commit(); c.close()
        return render_template('success.html',student=s,marked_at=now,already=False)
    return render_template('index.html',error=None)
@app.route('/admin')
def admin():
    c=db(); rows=c.execute('SELECT s.student_id,s.name,a.attendance_date,a.marked_at,a.status FROM attendance a JOIN students s ON s.id=a.student_id ORDER BY a.marked_at DESC').fetchall(); present=c.execute("SELECT COUNT(*) c FROM attendance WHERE attendance_date=date('now')").fetchone()['c']; total=c.execute('SELECT COUNT(*) c FROM students WHERE active=1').fetchone()['c']; c.close(); return render_template('admin.html',rows=rows,present=present,total=total)
if __name__=='__main__': app.run(host='0.0.0.0',port=5000,debug=True)
