from flask import flash, render_template, redirect, request, session
from flask_app import app
from flask_app.models.usuario_m import Usuario
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt(app)

@app.route('/')
def index():
    session.pop('_flashes', None)  # Limpiar mensajes flash previos
    return render_template('index.html')

#Registrar/crear un usuario 
@app.route('/registrar', methods=['POST'])
def registrar():
    if request.form['password'] != request.form['confirmar_password']:
        flash("Las contraseñas no coinciden, inténtalo de nuevo ( ˶°ㅁ°) !!")
        return redirect('/')

    if not Usuario.validar_usuario(request.form):
        return redirect('/')
    
    pass_hasheado = bcrypt.generate_password_hash(request.form['password'])

    formulario = {
        "nombre": request.form['nombre'],
        "apellido": request.form['apellido'],
        "email": request.form['email'],
        "password": pass_hasheado
    }
    nuevo_id = Usuario.save(formulario)
    session['usuario_id'] = nuevo_id
    session['nombre'] = request.form['nombre']
    flash("Te has registrado correctamente. ¡Bienvenid@! ꉂ(˵˃ ᗜ ˂˵)")
    return redirect('/dashboard')

@app.route('/iniciar_sesion', methods=['POST'])
def iniciar_sesion():
    usuario = Usuario.get_by_email(request.form['email'])
    if usuario and bcrypt.check_password_hash(usuario.password, request.form['password']):
        session['usuario_id'] = usuario.id
        session['nombre'] = usuario.nombre
        return redirect('/dashboard')
    flash("Email y/o contraseña incorrectos. Inténtalo de nuevo (╯°□°)!!!!")
    return redirect('/')

@app.route('/cerrar_sesion', methods=['POST'])
def cerrar_sesion():
    session.clear()
    flash("Cerraste sesión correctamente. HASTA LA PRÓXIMAAA ₍^. .^₎Ⳋ")
    return redirect("/")