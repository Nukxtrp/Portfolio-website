from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('Index.html')

@app.route('/About')
def about():
    return render_template('About.html')

@app.route('/Contact')
def contact():
    return render_template('Contact.html')

@app.route('/Work')
def work():
    return render_template('Work.html')

if __name__ == '__main__':
    app.run(debug=True)