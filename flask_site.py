from flask import Flask
from markupsafe import escape
from flask import render_template

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] ="sqlite:///items.db
app.config['SQLACHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Item(db.model):
    idNum = db.Column(db.Integer, primary_key=True)
    name = db.column(db.String(100), nullable=False)

with app.app_context():
    db.create_all()


@app.route('/')
def index():
    items = Item.query.all()
    return render_template('index.html', items=items)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        name = request.form['name']
        new_item = Item(name=name)
        db.session.add(new_item)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('create.html')

@app.route('/update/<int:idNum>', methods=['GET', 'POST'])
def update(idNum):
    item = Item.query.get_or_404(idNum)
    if request.method == 'POST':
        item.name = request.form['name']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('update.html', item=item)

@app.route('/delete/<int:idNum>', methods=['POST'])
def delete(idNum):
    item = Item.query.get_or_404(idNum)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for('index'))



@app.route("/hello/")
@app.route("/hello/<user_name>")  # decorator
def hello(user_name=None):
    return render_template('home.html', user=user_name)

    # if user_name:
    #     return f"<h1>Hi {escape(user_name)}!</h1>"
    # else:
    #     return "<h1>Hi, world! No name nihhsaa</h1>"

# if __name__ == "__main__":
#     app.run(debug=True)
