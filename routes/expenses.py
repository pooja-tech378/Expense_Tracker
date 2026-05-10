from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db
from models.transaction import Expense
from datetime import datetime

expenses_bp = Blueprint('expenses', __name__, url_prefix='/expenses')

@expenses_bp.route('/')
@login_required
def index():
    expenses = Expense.query.filter_by(user_id=current_user.id).order_by(Expense.date.desc()).all()
    return render_template('expenses.html', expenses=expenses)

@expenses_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    if request.method == 'POST':
        amount = request.form.get('amount')
        category = request.form.get('category')
        description = request.form.get('description')
        date_str = request.form.get('date')
        
        try:
            expense_date = datetime.strptime(date_str, '%Y-%m-%d').date()
            new_expense = Expense(user_id=current_user.id, amount=float(amount), category=category, description=description, date=expense_date)
            db.session.add(new_expense)
            db.session.commit()
            flash('Expense added successfully!', 'success')
            return redirect(url_for('expenses.index'))
        except Exception as e:
            flash(f'Error adding expense: {str(e)}', 'danger')
            
    return render_template('add_expense.html')

@expenses_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    expense = Expense.query.get_or_404(id)
    if expense.user_id != current_user.id:
        flash('Unauthorized action.', 'danger')
        return redirect(url_for('expenses.index'))
        
    if request.method == 'POST':
        expense.amount = float(request.form.get('amount'))
        expense.category = request.form.get('category')
        expense.description = request.form.get('description')
        expense.date = datetime.strptime(request.form.get('date'), '%Y-%m-%d').date()
        
        db.session.commit()
        flash('Expense updated successfully!', 'success')
        return redirect(url_for('expenses.index'))
        
    return render_template('edit_expense.html', expense=expense)

@expenses_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    expense = Expense.query.get_or_404(id)
    if expense.user_id == current_user.id:
        db.session.delete(expense)
        db.session.commit()
        flash('Expense deleted successfully!', 'success')
    else:
        flash('Unauthorized action.', 'danger')
    return redirect(url_for('expenses.index'))
