from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, PasswordField, SubmitField, URLField, BooleanField, SelectField
from wtforms.validators import DataRequired, Email, Length, EqualTo, Optional

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()], 
                       render_kw={"placeholder": "Seu email", "class": "form-control"})
    password = PasswordField('Senha', validators=[DataRequired()],
                            render_kw={"placeholder": "Sua senha", "class": "form-control"})
    submit = SubmitField('Entrar', render_kw={"class": "btn btn-primary w-100"})

class RegisterForm(FlaskForm):
    name = StringField('Nome Completo', validators=[DataRequired(), Length(min=2, max=100)],
                      render_kw={"placeholder": "Seu nome completo", "class": "form-control"})
    email = StringField('Email', validators=[DataRequired(), Email()],
                       render_kw={"placeholder": "Seu email", "class": "form-control"})
    password = PasswordField('Senha', validators=[DataRequired(), Length(min=6)],
                            render_kw={"placeholder": "Crie uma senha", "class": "form-control"})
    password_confirm = PasswordField('Confirmar Senha', 
                                   validators=[DataRequired(), EqualTo('password', message='As senhas devem coincidir')],
                                   render_kw={"placeholder": "Confirme sua senha", "class": "form-control"})
    is_technician = BooleanField('Sou um técnico de suporte', render_kw={"class": "form-check-input"})
    submit = SubmitField('Cadastrar', render_kw={"class": "btn btn-primary w-100"})

class BugForm(FlaskForm):
    title = StringField('Título do Bug', validators=[DataRequired(), Length(min=5, max=200)],
                       render_kw={"placeholder": "Descreva brevemente o problema", "class": "form-control"})
    description = TextAreaField('Descrição Detalhada', validators=[DataRequired(), Length(min=20)],
                               render_kw={"placeholder": "Descreva o problema em detalhes, incluindo passos para reproduzir", 
                                        "class": "form-control", "rows": "5"})
    url = URLField('URL (opcional)', validators=[Optional()],
                   render_kw={"placeholder": "URL onde o problema ocorre", "class": "form-control"})
    priority = SelectField('Prioridade', 
                          choices=[('baixa', 'Baixa'), ('normal', 'Normal'), ('alta', 'Alta'), ('urgente', 'Urgente')],
                          default='normal',
                          validators=[DataRequired()],
                          render_kw={"class": "form-control"})
    submit = SubmitField('Adicionar Bug', render_kw={"class": "btn btn-primary"})

class EditBugForm(FlaskForm):
    title = StringField('Título do Bug', validators=[DataRequired(), Length(min=5, max=200)],
                       render_kw={"class": "form-control"})
    description = TextAreaField('Descrição Detalhada', validators=[DataRequired(), Length(min=20)],
                               render_kw={"class": "form-control", "rows": "5"})
    url = URLField('URL (opcional)', validators=[Optional()],
                   render_kw={"class": "form-control"})
    priority = SelectField('Prioridade', 
                          choices=[('baixa', 'Baixa'), ('normal', 'Normal'), ('alta', 'Alta'), ('urgente', 'Urgente')],
                          validators=[DataRequired()],
                          render_kw={"class": "form-control"})
    is_resolved = BooleanField('Bug Resolvido', render_kw={"class": "form-check-input"})
    submit = SubmitField('Atualizar Bug', render_kw={"class": "btn btn-primary"})

class TechnicianBugForm(FlaskForm):
    status = SelectField('Status', 
                        choices=[('novo', 'Novo'), ('em_analise', 'Em Análise'), ('resolvido', 'Resolvido')],
                        validators=[DataRequired()],
                        render_kw={"class": "form-control"})
    priority = SelectField('Prioridade', 
                          choices=[('baixa', 'Baixa'), ('normal', 'Normal'), ('alta', 'Alta'), ('urgente', 'Urgente')],
                          validators=[DataRequired()],
                          render_kw={"class": "form-control"})
    submit = SubmitField('Atualizar Status', render_kw={"class": "btn btn-primary"})

class CommentForm(FlaskForm):
    content = TextAreaField('Adicionar Comentário', validators=[DataRequired(), Length(min=1, max=1000)],
                           render_kw={"placeholder": "Digite sua mensagem aqui...", 
                                    "class": "form-control", "rows": "3"})
    submit = SubmitField('Enviar Comentário', render_kw={"class": "btn btn-primary"})
