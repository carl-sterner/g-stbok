from flask import Flask, render_template, request, redirect, url_for, flash
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'hemlig-nyckel'

GUESTBOOK_FILE = 'guestbook.json'

def read_guestbook():
    """Läser gästboken från JSON-filen"""
    if not os.path.exists(GUESTBOOK_FILE):
        return []
    
    try:
        with open(GUESTBOOK_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def write_guestbook(entries):
    """Skriver gästboken till JSON-filen"""
    with open(GUESTBOOK_FILE, 'w', encoding='utf-8') as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    """Visar gästboken och formuläret"""
    entries = read_guestbook()
    #senaste först
    entries.reverse()
    return render_template('index.html', entries=entries)

@app.route('/add', methods=['POST'])
def add_entry():
    """Lägger till ett nytt inlägg i gästboken"""
    # hämta data från formuläret
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    homepage = request.form.get('homepage', '').strip()
    comment = request.form.get('comment', '').strip()
    
    # validering
    if not name or not comment:
        flash('Namn och kommentar måste fyllas i!', 'error')
        return redirect(url_for('index'))
    
    # nytt inlägg
    new_entry = {
        'name': name,
        'email': email,
        'homepage': homepage,
        'comment': comment,
        'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    entries = read_guestbook()
    
    entries.append(new_entry)
    
    write_guestbook(entries)
    
    flash('Ditt inlägg har lagts till!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)