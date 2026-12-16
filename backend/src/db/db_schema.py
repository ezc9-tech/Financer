from typing import Optional
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
     pass

class User(Base):
    __tablename__ = "users"
     
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    date_of_birth: Mapped[str] = mapped_column()
    created_at: Mapped[str] = mapped_column()
         
class Account(Base):
    __tablename__ = "accounts"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    
class Auth(Base):
    __tablename__ = "auth"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    
class Income(Base):
    __tablename__ = "income"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    
class Expense(Base):
    __tablename__ = "expenses"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    
class Budget(Base):
    __tablename__ = "budgets"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    
class BudgetCategorie(Base):
    __tablename__ = "budget_categories"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    
class SavingsGoal(Base):
    __tablename__ = "savings_goals"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    
class RecurringExpense(Base):
    __tablename__ = "recurring_expenses"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    
class Transfer(Base):
    __tablename__ = "transfers"
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)