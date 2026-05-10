from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models.transaction import Expense, Income
from sqlalchemy import func

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
@login_required
def index():
    # Calculate Total Income
    total_income = Income.query.with_entities(func.sum(Income.amount)).filter_by(user_id=current_user.id).scalar() or 0.0
    
    # Calculate Total Expenses
    total_expense = Expense.query.with_entities(func.sum(Expense.amount)).filter_by(user_id=current_user.id).scalar() or 0.0
    
    # Calculate Balance
    balance = total_income - total_expense
    
    # Recent Transactions
    recent_expenses = Expense.query.filter_by(user_id=current_user.id).order_by(Expense.date.desc()).limit(5).all()
    recent_incomes = Income.query.filter_by(user_id=current_user.id).order_by(Income.date.desc()).limit(5).all()
    
    return render_template('dashboard.html', 
                           total_income=total_income, 
                           total_expense=total_expense, 
                           balance=balance,
                           recent_expenses=recent_expenses,
                           recent_incomes=recent_incomes)
