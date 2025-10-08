from flask import Flask, render_template, request, redirect, url_for, flash, session, g
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash
import functools
from werkzeug.utils import secure_filename
from flask_wtf.csrf import CSRFProtect

UPLOAD_FOLDER = 'static/uploads/profile_pictures'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sosial_media_hemmelig_nøkkel'
app.config['DATABASE'] = 'social_media.db'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
csrf = CSRFProtect(app)

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_db():
    """Koble til databasen hvis det ikke allerede er en tilkobling."""
    if 'db' not in g:
        g.db = sqlite3.connect(app.config['DATABASE'])
        g.db.row_factory = sqlite3.Row 
    return g.db

@app.teardown_appcontext
def close_db(e=None):
    """Lukk databasetilkoblingen ved slutten av forespørselen."""
    db = g.pop('db', None)
    if db is not None:
        db.close()

def query_db(query, args=(), one=False):
    """Kjør en spørring mot databasen."""
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

def init_db_if_needed():
    """Initialiser databasen hvis den ikke eksisterer."""
    if not os.path.exists(app.config['DATABASE']):
        from init_db import init_db
        init_db()

def login_required(view):
    """Dekoratør for å kreve innlogging for visse visninger."""
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return view(**kwargs)
    return wrapped_view

# NOTE: left join is used to get all posts and comments, even if there are no comments or likes
@app.route('/')
def index():
    """Hovedsiden viser innlegg fra alle brukere."""
    if 'user_id' in session:
        posts = query_db('''
            SELECT 
                p.post_id, p.content, p.image_url, p.created_at,
                u.username, u.profile_picture,
                COUNT(DISTINCT l.user_id) AS like_count,
                COUNT(DISTINCT c.comment_id) AS comment_count
            FROM posts p
            JOIN users u ON p.user_id = u.user_id
            LEFT JOIN likes l ON p.post_id = l.post_id
            LEFT JOIN comments c ON p.post_id = c.post_id
            GROUP BY p.post_id
            ORDER BY p.created_at DESC
        ''')
        return render_template('index.html', posts=posts)
    return render_template('welcome.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registrer en ny bruker."""
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        full_name = request.form['full_name']
        
        db = get_db()
        error = None
        
        if query_db('SELECT 1 FROM users WHERE username = ?', [username], one=True):
            error = 'Brukernavnet er allerede i bruk.'
        elif query_db('SELECT 1 FROM users WHERE email = ?', [email], one=True):
            error = 'E-postadressen er allerede i bruk.'
        
        if error is None:
            db.execute(
                'INSERT INTO users (username, email, password_hash, full_name) VALUES (?, ?, ?, ?)',
                (username, email, generate_password_hash(password), full_name)
            )
            db.commit()
            flash('Registrering vellykket! Du kan nå logge inn.')
            return redirect(url_for('login'))
        
        flash(error)
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Logg inn en eksisterende bruker."""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        error = None
        user = query_db('SELECT * FROM users WHERE username = ?', [username], one=True)
        
        if user is None:
            error = 'Ugyldig brukernavn.'
        elif not check_password_hash(user['password_hash'], password):
            error = 'Ugyldig passord.'
        
        if error is None:
            session.clear()
            session['user_id'] = user['user_id']
            session['username'] = user['username']
            session['profile_picture'] = user['profile_picture']
            return redirect(url_for('index'))
        
        flash(error)
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logg ut brukeren."""
    session.clear()
    return redirect(url_for('index'))

# NOTE: left join is used to get all posts and comments, even if there are no comments or likes
@app.route('/profile/<username>')
def profile(username):
    """Vis brukerprofil."""
    user = query_db('SELECT * FROM users WHERE username = ?', [username], one=True)
    if user is None:
        flash('Bruker ikke funnet.')
        return redirect(url_for('index'))
    
    stats = query_db('''
        SELECT 
            COUNT(DISTINCT p.post_id) AS post_count,
            COUNT(DISTINCT f_followers.follower_id) AS follower_count,
            COUNT(DISTINCT f_following.followed_id) AS following_count
        FROM users u
        LEFT JOIN posts p ON u.user_id = p.user_id
        LEFT JOIN follows f_followers ON u.user_id = f_followers.followed_id
        LEFT JOIN follows f_following ON u.user_id = f_following.follower_id
        WHERE u.user_id = ?
    ''', [user['user_id']], one=True)
    
    posts = query_db('''
        SELECT 
            p.post_id, p.content, p.image_url, p.created_at,
            COUNT(DISTINCT l.user_id) AS like_count,
            COUNT(DISTINCT c.comment_id) AS comment_count
        FROM posts p
        LEFT JOIN likes l ON p.post_id = l.post_id
        LEFT JOIN comments c ON p.post_id = c.post_id
        WHERE p.user_id = ?
        GROUP BY p.post_id
        ORDER BY p.created_at DESC
    ''', [user['user_id']])
    
    interests = query_db('''
        SELECT i.name
        FROM interests i
        JOIN user_interests ui ON i.interest_id = ui.interest_id
        WHERE ui.user_id = ?
    ''', [user['user_id']])
    
    is_following = False
    if 'user_id' in session:
        is_following = query_db('''
            SELECT 1 FROM follows 
            WHERE follower_id = ? AND followed_id = ?
        ''', [session['user_id'], user['user_id']], one=True) is not None
    
    return render_template('profile.html', user=user, stats=stats, posts=posts, 
                          interests=interests, is_following=is_following)

@app.route('/post/new', methods=['GET', 'POST'])
@login_required
def new_post():
    """Opprett et nytt innlegg."""
    if request.method == 'POST':
        content = request.form['content']
        image_url = request.form.get('image_url', '')
        
        if not content:
            flash('Innhold er påkrevd.')
            return render_template('new_post.html')
        
        db = get_db()
        db.execute(
            'INSERT INTO posts (user_id, content, image_url) VALUES (?, ?, ?)',
            (session['user_id'], content, image_url)
        )
        db.commit()
        
        flash('Innlegg opprettet!')
        return redirect(url_for('index'))
    
    return render_template('new_post.html')


@app.route('/post/<int:post_id>')
def view_post(post_id):
    """Vis et enkelt innlegg med kommentarer."""
    post = query_db('''
        SELECT 
            p.post_id, p.content, p.image_url, p.created_at,
            u.user_id, u.username, u.profile_picture
        FROM posts p
        JOIN users u ON p.user_id = u.user_id
        WHERE p.post_id = ?
    ''', [post_id], one=True)
    
    if post is None:
        flash('Innlegg ikke funnet.')
        return redirect(url_for('index'))
    
    comments = query_db('''
        SELECT 
            c.comment_id, c.content, c.created_at,
            u.user_id, u.username, u.profile_picture
        FROM comments c
        JOIN users u ON c.user_id = u.user_id
        WHERE c.post_id = ?
        ORDER BY c.created_at
    ''', [post_id])
    
    has_liked = False
    if 'user_id' in session:
        has_liked = query_db('''
            SELECT 1 FROM likes 
            WHERE user_id = ? AND post_id = ?
        ''', [session['user_id'], post_id], one=True) is not None
    
    like_count = query_db('''
        SELECT COUNT(*) as count FROM likes WHERE post_id = ?
    ''', [post_id], one=True)['count']
    
    return render_template('view_post.html', post=post, comments=comments, 
                          has_liked=has_liked, like_count=like_count)

@app.route('/post/<int:post_id>/comment', methods=['POST'])
@login_required
def add_comment(post_id):
    """Legg til en kommentar på et innlegg."""
    content = request.form['content']
    
    if not content:
        flash('Kommentarinnhold er påkrevd.')
        return redirect(url_for('view_post', post_id=post_id))
    
    db = get_db()
    db.execute(
        'INSERT INTO comments (post_id, user_id, content) VALUES (?, ?, ?)',
        (post_id, session['user_id'], content)
    )
    db.commit()
    
    flash('Kommentar lagt til!')
    return redirect(url_for('view_post', post_id=post_id))

@app.route('/post/<int:post_id>/like', methods=['POST'])
@login_required
def like_post(post_id):
    """Like eller unlike et innlegg."""
    db = get_db()
    
    has_liked = query_db('''
        SELECT 1 FROM likes 
        WHERE user_id = ? AND post_id = ?
    ''', [session['user_id'], post_id], one=True) is not None
    
    if has_liked:
        db.execute(
            'DELETE FROM likes WHERE user_id = ? AND post_id = ?',
            (session['user_id'], post_id)
        )
        action = 'unliked'
    else:
        db.execute(
            'INSERT INTO likes (user_id, post_id) VALUES (?, ?)',
            (session['user_id'], post_id)
        )
        action = 'liked'
    
    db.commit()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        like_count = query_db('''
            SELECT COUNT(*) as count FROM likes WHERE post_id = ?
        ''', [post_id], one=True)['count']
        return {'success': True, 'action': action, 'like_count': like_count}
    
    return redirect(url_for('view_post', post_id=post_id))

# NOTE: left join is used to get all posts and comments, even if there are no comments or likes
@app.route('/search', methods=['GET'])
def search():
    """Søk etter innlegg basert på nøkkelord."""
    query = request.args.get('q', '')
    
    if not query:
        return render_template('search.html', posts=[], query='')
    
    posts = query_db('''
        SELECT 
            p.post_id, p.content, p.image_url, p.created_at,
            u.username, u.profile_picture,
            COUNT(DISTINCT l.user_id) AS like_count,
            COUNT(DISTINCT c.comment_id) AS comment_count
        FROM posts p
        JOIN users u ON p.user_id = u.user_id
        LEFT JOIN likes l ON p.post_id = l.post_id
        LEFT JOIN comments c ON p.post_id = c.post_id
        WHERE p.content LIKE ?
        GROUP BY p.post_id
        ORDER BY p.created_at DESC
    ''', ['%' + query + '%'])
    
    return render_template('search.html', posts=posts, query=query)

@app.route('/follow/<int:user_id>', methods=['POST'])
@login_required
def follow_user(user_id):
    """Følg eller slutt å følge en bruker."""
    if user_id == session['user_id']:
        flash('Du kan ikke følge deg selv.')
        return redirect(request.referrer or url_for('index'))
    
    db = get_db()
    
    is_following = query_db('''
        SELECT 1 FROM follows 
        WHERE follower_id = ? AND followed_id = ?
    ''', [session['user_id'], user_id], one=True) is not None
    
    if is_following:
        db.execute(
            'DELETE FROM follows WHERE follower_id = ? AND followed_id = ?',
            (session['user_id'], user_id)
        )
        flash('Du følger ikke lenger denne brukeren.')
    else:
        db.execute(
            'INSERT INTO follows (follower_id, followed_id) VALUES (?, ?)',
            (session['user_id'], user_id)
        )
        flash('Du følger nå denne brukeren.')
    
    db.commit()
    return redirect(request.referrer or url_for('index'))

@app.route('/interests')
@login_required
def interests():
    """Vis og administrer brukerens interesser."""
    all_interests = query_db('SELECT * FROM interests ORDER BY name')
    
    user_interests = query_db('''
        SELECT interest_id FROM user_interests WHERE user_id = ?
    ''', [session['user_id']])
    user_interest_ids = [ui['interest_id'] for ui in user_interests]
    
    return render_template('interests.html', all_interests=all_interests, 
                          user_interest_ids=user_interest_ids)

@app.route('/interests/update', methods=['POST'])
@login_required
def update_interests():
    """Oppdater brukerens interesser."""
    selected_interests = request.form.getlist('interests')
    
    db = get_db()
    
    db.execute('DELETE FROM user_interests WHERE user_id = ?', [session['user_id']])
    
    for interest_id in selected_interests:
        db.execute(
            'INSERT INTO user_interests (user_id, interest_id) VALUES (?, ?)',
            (session['user_id'], interest_id)
        )
    
    db.commit()
    flash('Interesser oppdatert!')
    return redirect(url_for('profile', username=session['username']))

@app.route('/profile/update_picture', methods=['GET', 'POST'])
@login_required
def update_profile_picture():
    """Oppdater brukerens profilbilde."""
    if request.method == 'POST':
        if 'profile_picture' not in request.files:
            flash('Ingen fil valgt')
            return redirect(request.url)
        
        file = request.files['profile_picture']
        
        if file.filename == '':
            flash('Ingen fil valgt')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            
            filename = f"{session['user_id']}_{filename}"
            
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            
            db = get_db()
            profile_picture_path = f"/static/uploads/profile_pictures/{filename}"
            db.execute(
                'UPDATE users SET profile_picture = ?, updated_at = CURRENT_TIMESTAMP WHERE user_id = ?',
                (profile_picture_path, session['user_id'])
            )
            db.commit()
            
            session['profile_picture'] = profile_picture_path
            
            flash('Profilbilde oppdatert!')
            return redirect(url_for('profile', username=session['username']))
        else:
            flash('Tillatte filtyper er png, jpg, jpeg, gif')
            return redirect(request.url)
    
    return render_template('update_profile_picture.html')

@app.route('/delete_account', methods=['GET', 'POST'])
@login_required
def delete_account():
    """Slett brukerkonto."""
    if request.method == 'POST':
        try:
            db = get_db()
            # Slett brukeren - dette vil automatisk slette alle relaterte data pga. ON DELETE CASCADE
            db.execute('DELETE FROM users WHERE user_id = ?', [session['user_id']])
            db.commit()
            
            session.clear()
            flash('Din konto har blitt slettet.')
            return redirect(url_for('index'))
        except Exception as e:
            db.rollback()
            flash('Det oppstod en feil ved sletting av kontoen. Vennligst prøv igjen.')
            return redirect(url_for('profile', username=session['username']))
    
    return render_template('delete_account.html')

@app.route('/post/<int:post_id>/delete', methods=['POST'])
@login_required
def delete_post(post_id):
    """Slett et innlegg."""
    post = query_db('SELECT user_id FROM posts WHERE post_id = ?', [post_id], one=True)
    
    if post is None:
        flash('Innlegg ikke funnet.')
        return redirect(url_for('index'))
    
    if post['user_id'] != session['user_id']:
        flash('Du har ikke tillatelse til å slette dette innlegget.')
        return redirect(url_for('view_post', post_id=post_id))
    
    db = get_db()
    db.execute('DELETE FROM posts WHERE post_id = ?', [post_id])
    db.commit()
    
    flash('Innlegget har blitt slettet.')
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db_if_needed()
    app.run(debug=True) 