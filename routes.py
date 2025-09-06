from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from app import app, db
from models import User, Bug, Comment
from forms import LoginForm, RegisterForm, BugForm, EditBugForm, CommentForm, TechnicianBugForm
from functools import wraps

def technician_required(f):
    """Decorator to require technician role"""
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_technician:
            flash('Acesso negado. Esta área é restrita a técnicos.', 'danger')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Homepage - shows login/register if not authenticated, dashboard if authenticated"""
    if current_user.is_authenticated:
        if current_user.is_technician:
            return redirect(url_for('technician_dashboard'))
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and check_password_hash(user.password_hash, form.password.data):
            login_user(user)
            flash('Login realizado com sucesso!', 'success')
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            # Redirect technicians to their special dashboard
            if user.is_technician:
                return redirect(url_for('technician_dashboard'))
            else:
                return redirect(url_for('dashboard'))
        flash('Email ou senha incorretos.', 'danger')
    
    return render_template('login.html', form=form)

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = RegisterForm()
    if form.validate_on_submit():
        # Check if user already exists
        existing_user = User.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash('Este email já está cadastrado. Faça login ou use outro email.', 'danger')
            return render_template('register.html', form=form)
        
        # Create new user
        user = User(
            name=form.name.data,
            email=form.email.data,
            password_hash=generate_password_hash(form.password.data),
            is_technician=form.is_technician.data
        )
        db.session.add(user)
        db.session.commit()
        
        login_user(user)
        flash('Cadastro realizado com sucesso! Bem-vindo ao DebugMentor!', 'success')
        # Redirect technicians to their special dashboard
        if user.is_technician:
            return redirect(url_for('technician_dashboard'))
        else:
            return redirect(url_for('dashboard'))
    
    return render_template('register.html', form=form)

@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard showing their bugs"""
    # Redirect technicians to their special dashboard
    if current_user.is_technician:
        return redirect(url_for('technician_dashboard'))
    bugs = Bug.query.filter_by(user_id=current_user.id).order_by(Bug.created_at.desc()).all()
    return render_template('dashboard.html', bugs=bugs)

@app.route('/add_bug', methods=['GET', 'POST'])
@login_required
def add_bug():
    """Add a new bug"""
    form = BugForm()
    if form.validate_on_submit():
        bug = Bug(
            title=form.title.data,
            description=form.description.data,
            url=form.url.data if form.url.data else None,
            priority=form.priority.data,
            user_id=current_user.id
        )
        db.session.add(bug)
        db.session.commit()
        flash('Bug adicionado com sucesso!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('dashboard.html', form=form, show_form=True, bugs=Bug.query.filter_by(user_id=current_user.id).order_by(Bug.created_at.desc()).all())

@app.route('/edit_bug/<int:bug_id>', methods=['GET', 'POST'])
@login_required
def edit_bug(bug_id):
    """Edit an existing bug"""
    bug = Bug.query.get_or_404(bug_id)
    
    # Ensure user can only edit their own bugs
    if bug.user_id != current_user.id:
        flash('Você não tem permissão para editar este bug.', 'danger')
        return redirect(url_for('dashboard'))
    
    form = EditBugForm(obj=bug)
    if form.validate_on_submit():
        bug.title = form.title.data
        bug.description = form.description.data
        bug.url = form.url.data if form.url.data else None
        bug.priority = form.priority.data
        bug.is_resolved = form.is_resolved.data
        db.session.commit()
        flash('Bug atualizado com sucesso!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('dashboard.html', edit_form=form, editing_bug=bug, bugs=Bug.query.filter_by(user_id=current_user.id).order_by(Bug.created_at.desc()).all())

@app.route('/delete_bug/<int:bug_id>', methods=['POST'])
@login_required
def delete_bug(bug_id):
    """Delete a bug"""
    bug = Bug.query.get_or_404(bug_id)
    
    # Ensure user can only delete their own bugs
    if bug.user_id != current_user.id:
        flash('Você não tem permissão para excluir este bug.', 'danger')
        return redirect(url_for('dashboard'))
    
    db.session.delete(bug)
    db.session.commit()
    flash('Bug excluído com sucesso!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/toggle_bug/<int:bug_id>', methods=['POST'])
@login_required
def toggle_bug(bug_id):
    """Toggle bug resolved status"""
    bug = Bug.query.get_or_404(bug_id)
    
    # Ensure user can only toggle their own bugs
    if bug.user_id != current_user.id:
        flash('Você não tem permissão para modificar este bug.', 'danger')
        return redirect(url_for('dashboard'))
    
    bug.is_resolved = not bug.is_resolved
    # Sync the status field with is_resolved
    if bug.is_resolved:
        bug.status = 'resolvido'
    else:
        # If reopening, check if it has a technician assigned
        if bug.technician_id:
            bug.status = 'em_analise'
        else:
            bug.status = 'novo'
    db.session.commit()
    status = "resolvido" if bug.is_resolved else "não resolvido"
    flash(f'Bug marcado como {status}!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    flash('Logout realizado com sucesso!', 'info')
    return redirect(url_for('index'))

# Technician routes
@app.route('/technician/dashboard')
@technician_required
def technician_dashboard():
    """Technician dashboard showing all bugs from all users"""
    # Get filter parameters
    status_filter = request.args.get('status', 'all')
    priority_filter = request.args.get('priority', 'all')
    
    # Build query
    query = Bug.query
    
    if status_filter != 'all':
        query = query.filter_by(status=status_filter)
    if priority_filter != 'all':
        query = query.filter_by(priority=priority_filter)
    
    bugs = query.order_by(Bug.created_at.desc()).all()
    
    return render_template('technician_dashboard.html', bugs=bugs, 
                         status_filter=status_filter, 
                         priority_filter=priority_filter)

@app.route('/technician/bug/<int:bug_id>')
@technician_required
def technician_bug_detail(bug_id):
    """Technician view of bug with ability to update status and comment"""
    bug = Bug.query.get_or_404(bug_id)
    form = TechnicianBugForm(obj=bug)
    comment_form = CommentForm()
    
    return render_template('technician_bug_detail.html', 
                         bug=bug, 
                         form=form, 
                         comment_form=comment_form)

@app.route('/technician/bug/<int:bug_id>/assign', methods=['POST'])
@technician_required
def assign_bug(bug_id):
    """Assign bug to current technician"""
    bug = Bug.query.get_or_404(bug_id)
    bug.technician_id = current_user.id
    bug.status = 'em_analise'
    db.session.commit()
    flash(f'Bug #{bug.id} foi atribuído a você!', 'success')
    return redirect(url_for('technician_bug_detail', bug_id=bug.id))

@app.route('/technician/bug/<int:bug_id>/update', methods=['POST'])
@technician_required
def update_bug_status(bug_id):
    """Update bug status and priority"""
    bug = Bug.query.get_or_404(bug_id)
    form = TechnicianBugForm()
    
    if form.validate_on_submit():
        bug.status = form.status.data
        bug.priority = form.priority.data
        if form.status.data == 'resolvido':
            bug.is_resolved = True
        else:
            bug.is_resolved = False
        db.session.commit()
        flash('Status do bug atualizado com sucesso!', 'success')
    
    return redirect(url_for('technician_bug_detail', bug_id=bug.id))

# Bug detail and comments routes (for both clients and technicians)
@app.route('/bug/<int:bug_id>')
@login_required
def bug_detail(bug_id):
    """Detailed view of a bug with comments"""
    bug = Bug.query.get_or_404(bug_id)
    
    # Check access - users can only see their own bugs unless they're technicians
    if not current_user.is_technician and bug.user_id != current_user.id:
        flash('Você não tem permissão para visualizar este bug.', 'danger')
        return redirect(url_for('dashboard'))
    
    comment_form = CommentForm()
    
    # Redirect technicians to their specific view
    if current_user.is_technician:
        return redirect(url_for('technician_bug_detail', bug_id=bug_id))
    
    return render_template('bug_detail.html', bug=bug, comment_form=comment_form)

@app.route('/bug/<int:bug_id>/comment', methods=['POST'])
@login_required
def add_comment(bug_id):
    """Add a comment to a bug"""
    bug = Bug.query.get_or_404(bug_id)
    
    # Check access
    if not current_user.is_technician and bug.user_id != current_user.id:
        flash('Você não tem permissão para comentar neste bug.', 'danger')
        return redirect(url_for('dashboard'))
    
    form = CommentForm()
    if form.validate_on_submit():
        comment = Comment(
            content=form.content.data,
            bug_id=bug.id,
            user_id=current_user.id
        )
        db.session.add(comment)
        db.session.commit()
        flash('Comentário adicionado com sucesso!', 'success')
        
        # Redirect based on user type
        if current_user.is_technician:
            return redirect(url_for('technician_bug_detail', bug_id=bug.id))
        else:
            return redirect(url_for('bug_detail', bug_id=bug.id))
    
    # If form validation fails, redirect back
    if current_user.is_technician:
        return redirect(url_for('technician_bug_detail', bug_id=bug.id))
    else:
        return redirect(url_for('bug_detail', bug_id=bug.id))

# Footer pages
@app.route('/sobre')
def sobre():
    """About page"""
    return render_template('base.html', page_title="Sobre", content="<h2>Sobre o DebugMentor</h2><p>DebugMentor é uma plataforma de inteligência artificial para auxiliar desenvolvedores na correção de bugs e debugging de aplicações.</p>")

@app.route('/suporte')
def suporte():
    """Support page"""
    return render_template('base.html', page_title="Suporte", content="<h2>Suporte</h2><p>Para obter suporte, entre em contato conosco através do email: suporte@debugmentor.com</p>")

@app.route('/precos')
def precos():
    """Pricing page"""
    return render_template('base.html', page_title="Preços", content="<h2>Preços</h2><p>Consulte nossos planos e preços para encontrar a melhor opção para suas necessidades de debugging.</p>")
