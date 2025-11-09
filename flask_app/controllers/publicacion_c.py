from flask import render_template, redirect, request, session, flash
from flask_app import app
from flask_app.models.publicacion_m import Publicacion
from flask_app.models.me_gusta import Me_gusta

@app.route('/dashboard')
def mostrar():
    if 'usuario_id' not in session:
        return redirect('/')
    
    publicaciones = Publicacion.get_all()
    
    for publicacion in publicaciones:
        publicacion.total_likes = Me_gusta.contar_likes({"publicacion_id": publicacion.id})
        publicacion.dio_like = Me_gusta.usuario_dio_like({
            "usuario_id": session['usuario_id'],
            "publicacion_id": publicacion.id
        })

    return render_template('dashboard.html', publicaciones=publicaciones)

@app.route('/crear_publicacion', methods=['POST'])
def crear_publicacion():
   nueva_publicacion = {
       "nombre_estrella": request.form['nombre_estrella'],
       "fecha_encuentro": request.form['fecha_encuentro'],
       "lugar_encuentro": request.form['lugar_encuentro'],
       "descripcion": request.form['descripcion'],
       "usuario_id": session['usuario_id']
   }

   Publicacion.save(nueva_publicacion)
   return redirect("/dashboard")

@app.route('/editar_publicacion/<int:id>')
def editar_publicacion(id):
    if 'usuario_id' not in session:
        return redirect('/')

    publicacion = Publicacion.get_by_id({"id": id})

    if not publicacion or publicacion.usuario_id != session['usuario_id']:
        flash("No puedes editar publicaciones que no son tuyas.", "error")
        return redirect('/dashboard')

    return render_template('editar.html', publicacion=publicacion)

@app.route('/editar_publicacion/<int:id>', methods=['POST'])
def actualizar_publicacion(id):
    if 'usuario_id' not in session:
        return redirect('/')
    data = {
        "id": id,
        "nombre_estrella": request.form['nombre_estrella'],
        "fecha_encuentro": request.form['fecha_encuentro'],
        "lugar_encuentro": request.form['lugar_encuentro'],
        "descripcion": request.form['descripcion']
    }
    Publicacion.update(data)
    return redirect('/dashboard')


@app.route('/eliminar_publicacion/<int:id>', methods=['POST'])
def eliminar_publicacion(id):
    print("Llegó a eliminar_publicacion")
    if 'usuario_id' not in session:
        return redirect('/')

    publicacion = Publicacion.get_by_id({"id": id})

    if not publicacion or publicacion.usuario_id != session['usuario_id']:
        return redirect('/dashboard')

    Publicacion.eliminar({"id": id})
    flash("Publicación eliminada correctamente.", "success")
    return redirect('/dashboard')


@app.route('/like/<int:publicacion_id>', methods=['POST'])
def dar_like(publicacion_id):
    if 'usuario_id' not in session:
        return redirect('/')

    data = {
        "usuario_id": session['usuario_id'],
        "publicacion_id": publicacion_id
    }

    if not Me_gusta.usuario_dio_like(data):
        Me_gusta.agregar_like(data)

    return redirect('/dashboard')