from flask import Flask,render_template,request
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
db = SQLAlchemy(app)
class Card(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100),nullable=False)
    text = db.Column(db.Text,nullable=False)
    def __repr__(self):
        return f"Card: {self.id}"
@app.route('/')
def index():
    cards = Card.query.order_by(Card.id).all()
    return render_template('index.html',cards = cards)
@app.route('/card/<int:id>')
def card(id):
    card = Card.query.get(id)
    return render_template('card.html', card=card)
@app.route('/create', methods=['GET','POST'])
def create():
    if request.method == 'POST':
        # Obtenemos los datos del formulario
        title = request.form['title']
        subtitle = request.form['subtitle']
        text = request.form['text']

        # Creamos un objeto Card con la info
        card = Card(title=title, subtitle=subtitle, text=text)

        # Guardamos en la base de datos
        db.session.add(card)
        db.session.commit()
        return "Entrada guardada con éxito"
    return render_template('create.html')
with app.app_context():
    db.create_all()
if __name__ == '__main__':
    app.run(debug=True)
