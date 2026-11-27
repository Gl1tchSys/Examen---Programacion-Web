from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():

    return render_template('index.html')

# EJERCICIO 1: CÁLCULO DE COMPRAS

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():

    resultado = None
    
    if request.method == 'POST':

        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        precio_tarros = 9000
        total = cantidad * precio_tarros

        if edad < 18:
            descuento = 0

        elif edad <= 30:
            descuento = 0.15

        else:
            descuento = 0.25

        total_pagar = total - (total * descuento)

        resultado = {
            'nombre': nombre,
            'total': total,
            'descuento': int(descuento * 100),
            'total_pagar': int(total_pagar)
        }

    return render_template('ejercicio1.html', resultado=resultado)

# EJERCICIO 2: INICIO DE SESIÓN

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():

    mensaje = None

    if request.method == 'POST':

        usuario = request.form['usuario']
        contrasena = request.form['contrasena']

        if usuario == 'juan' and contrasena == 'admin':
            mensaje = 'Bienvenido administrador juan'

        elif usuario == 'pepe' and contrasena == 'user':
            mensaje = 'Bienvenido usuario pepe'

        else:
            mensaje = 'Usuario o contraseña incorrectos'

    return render_template('ejercicio2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run(debug=True)
