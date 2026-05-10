from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db
from models.transaction import Income
from datetime import datetime

incomes_bp = Blueprint('incomes', __name__, url_prefix='/incomes')

@incomes_bp.route('/')
@login_required
def index():
    incomes = Income.query.filter_by(user_id=current_user.id).order_by(Income.date.desc()).all()
    return render_template('incomes.html', incomes=incomes)

@incomes_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        amount = request.form.get('amount')
        source = request.form.get('source')
        date_str = request.form.get('date')
        
        try:
            income_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            new_income = Income(user_id=current_user.id, amount=float(amount), source=source, date=income_date)
            db.session.add(new_income)
            db.session.commit()
            flash('Income added successfully!', 'success')
            return redirect(url_for('incomes.index'))
        except Exception as e:
            flash(f'Error adding income: {str(e)}', 'danger')
            
    return render_template('add_income.html')

@incomes_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    income = Income.query.get_or_404(id)
    if income.user_id == current_user.id:
        db.session.delete(income)
        db.session.commit()
        flash('Income deleted successfully!', 'success')
    else:
        flash('Unauthorized action.', 'danger')
    return redirect(url_for('incomes.index'))
