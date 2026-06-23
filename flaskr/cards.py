import functools

from flask import (
    Blueprint, flash, g, redirect, render_template, request, session, url_for

)

from flask_login import LoginManager, login_required, current_user

from flaskr.db import get_db




bp = Blueprint('auth', __name__, url_prefix='/cards')


@bp.route('/create', methods=('GET', 'POST'))
@login_required
def create():
    if request.method == 'POST':
        
        word = request.form['fname']
        meaning = request.form['lname']
        synonyms = request.form['mname'] 
        
        db = get_db()
        error = None

        
        if not word:
            error = 'Word is required.'
        elif not meaning:
            error = 'Meaning is required.'

        
        if error is None:
            db.execute(
               
                "INSERT INTO card(word, meaning, synonyms, user_id) VALUES (?, ?, ?, ?)",
                (word, meaning, synonyms, g.user['id']),
            )
            db.commit()
            
            
            return redirect(url_for("cards.index"))


        flash(error)

    
    return render_template('cards/cards.html')



@bp.route('/')
@login_required
def index():



    db= get_db()

    cards= db.execute(
         'select * from card where user_id =?',
         (g.user['id'],),
    ).fetchall()


    return render_template('cards/cards.html', cards=cards)
    



    