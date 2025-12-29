# Importación
from flask import Flask, render_template, request, redirect, session, url_for
# Conexión de la biblioteca de bases de datos
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
# Establecer la clave secreta para la sesión.
app.secret_key = 'my_top_secret_123'
# Estableciendo conexión SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# Creando la DB
db = SQLAlchemy(app)
# Creando la tabla

class Card(db.Model):
    # Estableciendo los campos de enrada
    # id
    id = db.Column(db.Integer, primary_key=True)
    # título
    title = db.Column(db.String(100), nullable=False)
    # Descripción
    subtitle = db.Column(db.String(300), nullable=False)
    # Texto
    text = db.Column(db.Text, nullable=False)
    

    # Objeto de salida y su ID
    def __repr__(self):
        return f'<Card {self.id}>'
    

# Tarea #1. Crear la tabla de usuarios
class User(db.Model):
    # Creación de columnas
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(100), nullable=False)
    # Salida del objeto y del id
    def __repr__(self):
        return f'<User {self.id}>'

# Lanzamiento de la página de contenido
@app.route('/', methods=['GET','POST'])
def login():
        error = ''
        if request.method == 'POST':  # Comprueba si el método de la solicitud es POST
            form_login = request.form['email']  
            form_password = request.form['password']  # Obtiene el valor del campo 'password' del formulario
            
            #Asignación #4. Aplicar la autorización
            user = User.query.filter_by(email=form_login, password=form_password).first()              
            if user:  # Si se encuentra un usuario que coincide
                return redirect(url_for('index'))  # Redirige al usuario a la página de índice
            else:  # Si no se encuentra un usuario que coincida
                error = 'Credenciales inválidas. Por favor, inténtelo de nuevo.'  # Establece un mensaje de error
                return render_template('login.html', error=error)             
        else:  
            return render_template('login.html')



@app.route('/reg', methods=['GET','POST'])
def reg():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        #Asignación #3. Hacer que los datos del usuario se registren en la base de datos.
        new_user = User(username=username, email=email, password=password)
        db.session.add(new_user)
        db.session.commit()     
        return redirect('/')  
    else:    
        return render_template('registration.html')


# Iniciar página de contenido
@app.route('/index')
def index():
    # Tarea # 4. Asegúrese de que el usuario solo vea sus propias tarjetas
    cards = Card.query.order_by(Card.id).all()
    return render_template('index.html', cards=cards)

# Lanzando la página de la tarjeta
@app.route('/card/<int:id>')
def card(id):
    card = Card.query.get(id)

    return render_template('card.html', card=card)

# Iniciando la página de creación de tarjetas
@app.route('/create')
def create():
    return render_template('create_card.html')

# la forma de la tarjeta
@app.route('/form_create', methods=['GET','POST'])
def form_create():
    if request.method == 'POST':
        title =  request.form['title']
        subtitle =  request.form['subtitle']
        text =  request.form['text']

        # Tarea # 4. Hacer que la creación de la tarjeta se realice en nombre del usuario
        card = Card(title=title, subtitle=subtitle, text=text)

        db.session.add(card)
        db.session.commit()
        return redirect('/index')
    else:
        return render_template('create_card.html')

if __name__ == "__main__":
    app.run(debug=True)
