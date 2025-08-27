from flask import Flask, render_template
from .models import DB, User, Tweet
from dotenv import load_dotenv


def create_app():
    '''
    Create app factory
    '''
    load_dotenv()

    app = Flask(__name__)

    # database configurations
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # register database with the app
    DB.init_app(app)

    my_var = "Twitoff App"

    @app.route('/')
    def root():
        users = User.query.all()
        return render_template('base.html', title='Home', users=users)

    @app.route('/bananas')
    def bananas():
        return render_template('base.html', title='Bananas')
    
    @app.route('/reset')
    def reset():
        # Drop all database tables
        DB.drop_all()
        # Recreate all database tables according to the
        # indicated schema in models.py
        DB.create_all()
        return "database has been reset"
    
    @app.route('/populate')
    def populate():
        ryan = User(id=1, username='ryan')
        DB.session.add(ryan)
        julian = User(id=2, username='julian')
        DB.session.add(julian)

        # create two fake tweets in the DB
        tweet1 = Tweet(id=1, text="ryan's tweet text", user=ryan)
        tweet3 = Tweet(id=3, text="ryan's 2nd tweet text", user=ryan)
        tweet4 = Tweet(id=4, text="ryan's 3rd tweet text", user=ryan)
        DB.session.add(tweet1)
        DB.session.add(tweet3)
        DB.session.add(tweet4)
        tweet2 = Tweet(id=2, text="julian's tweet text", user=julian)
        tweet5 = Tweet(id=5, text="julian's 2nd tweet text", user=julian)
        tweet6 = Tweet(id=6, text="julian's 3rd tweet text", user=julian)
        DB.session.add(tweet2)
        DB.session.add(tweet5)
        DB.session.add(tweet6)

        # save the changes we just made to the database
        # "commit" the database changes
        DB.session.commit()

        return "database has been populated"

    return app
