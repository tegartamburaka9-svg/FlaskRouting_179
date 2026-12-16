from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)


@app.route('/')
def index():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form.get('nm', '').strip()
    else:
        user = request.args.get('nm', '').strip()

    if user:
        return redirect(url_for('success', name=user))

    # Belum ada nama: tampilkan form dari templates/login.html
    return render_template('login.html')


@app.route('/success/<path:name>')
def success(name):
    return render_template('success.html', name=name)


if __name__ == '__main__':
    app.run(debug=True)
