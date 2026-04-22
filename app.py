from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('instance/citas.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db()
    citas = conn.execute('SELECT * FROM pacientes ORDER BY fecha').fetchall()
    conn.close()
    return render_template('index.html', citas=citas)

@app.route('/agendar', methods=['GET', 'POST'])
def agendar():
    if request.method == 'POST':
        mascota = request.form.get('mascota')
        propietario = request.form.get('propietario')
        especie = request.form.get('especie')
        fecha = request.form.get('fecha')
        
        conn = get_db()
        conn.execute('INSERT INTO pacientes (mascota, propietario, especie, fecha) VALUES (?, ?, ?, ?)',
                     (mascota, propietario, especie, fecha))
        conn.commit()
        conn.close()
        
        return redirect(url_for('index'))
    
    return render_template('agendar.html')

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    conn = get_db()
    
    if request.method == 'POST':
        mascota = request.form.get('mascota')
        propietario = request.form.get('propietario')
        especie = request.form.get('especie')
        fecha = request.form.get('fecha')
        
        conn.execute('UPDATE pacientes SET mascota = ?, propietario = ?, especie = ?, fecha = ? WHERE id = ?',
                     (mascota, propietario, especie, fecha, id))
        conn.commit()
        conn.close()
        
        return redirect(url_for('index'))
    
    cita = conn.execute('SELECT * FROM pacientes WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('editar.html', cita=cita)

@app.route('/cancelar/<int:id>')
def cancelar(id):
    conn = get_db()
    conn.execute('DELETE FROM pacientes WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)