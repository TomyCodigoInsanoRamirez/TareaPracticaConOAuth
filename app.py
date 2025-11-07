from flask import Flask, url_for, session, redirect, render_template
from authlib.integrations.flask_client import OAuth
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY')

oauth = OAuth(app)

google = oauth.register(
    "myApp",
    client_id=os.getenv('GOOGLE_CLIENT_ID'),
    client_secret=os.getenv('GOOGLE_CLIENT_SECRET'),
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid email profile'},
)

@app.route('/')
def homepage():
    return render_template('index.html')

@app.route('/login')
def login():
    redirect_uri = url_for('authorize', _external=True)
    return google.authorize_redirect(redirect_uri)

@app.route('/authorize')
def authorize():
    token = google.authorize_access_token()
    session['user'] = token
    userinfo = token['userinfo']
    
    return render_template('profile.html',
        name=userinfo['given_name'],
        email=userinfo['email'],
        picture=userinfo.get('picture', 'https://i.imgur.com/8Km9q8O.png')
    )

if __name__ == '__main__':
    app.run(debug=True)