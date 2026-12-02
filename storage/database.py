"""SQLite storage starter.

The current application keeps records in memory while it runs.
This module is reserved for the next development stage: persistent SQLite storage.
"""
import sqlite3


def connect(database_name="student_savings.db"):
    return sqlite3.connect(database_name)
