from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, PasswordField, SubmitField, URLField, BooleanField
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
    submit = SubmitField('Cadastrar', render_kw={"class": "btn btn-primary w-100"})

class BugForm(FlaskForm):
    title = StringField('Título do Bug', validators=[DataRequired(), Length(min=5, max=200)],
                       render_kw={"placeholder": "Descreva brevemente o problema", "class": "form-control"})
    description = TextAreaField('Descrição Detalhada', validators=[DataRequired(), Length(min=20)],
                               render_kw={"placeholder": "Descreva o problema em detalhes, incluindo passos para reproduzir", 
                                        "class": "form-control", "rows": "5"})
    url = URLField('URL (opcional)', validators=[Optional()],
                   render_kw={"placeholder": "URL onde o problema ocorre", "class": "form-control"})
    submit = SubmitField('Adicionar Bug', render_kw={"class": "btn btn-primary"})

class EditBugForm(FlaskForm):
    title = StringField('Título do Bug', validators=[DataRequired(), Length(min=5, max=200)],
                       render_kw={"class": "form-control"})
    description = TextAreaField('Descrição Detalhada', validators=[DataRequired(), Length(min=20)],
                               render_kw={"class": "form-control", "rows": "5"})
    url = URLField('URL (opcional)', validators=[Optional()],
                   render_kw={"class": "form-control"})
    is_resolved = BooleanField('Bug Resolvido', render_kw={"class": "form-check-input"})
    submit = SubmitField('Atualizar Bug', render_kw={"class": "btn btn-primary"})
