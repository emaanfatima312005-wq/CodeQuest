
import sqlite3
import hashlib
import secrets
import hmac
from pathlib import Path
from datetime import datetime, timezone


# Database location
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DATABASE_PATH = DATA_DIR / "codequest.db"


def get_connection():
    """Create a connection to the CodeQuest database."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def get_current_time():
    return datetime.now(timezone.utc).isoformat()


def hash_password(password, salt=None):
    """Hash a password securely using PBKDF2."""
    if salt is None:
        salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        310000,
    )

    return salt.hex(), password_hash.hex()


def initialize_database():
    """Create all CodeQuest database tables."""

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                username TEXT NOT NULL UNIQUE,
                password_salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                python_experience TEXT DEFAULT 'Complete Beginner',
                created_at TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS assessment_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                score INTEGER NOT NULL,
                total_questions INTEGER NOT NULL,
                skill_level TEXT NOT NULL,
                answers_json TEXT NOT NULL,
                completed_at TEXT NOT NULL,
                FOREIGN KEY (student_id) REFERENCES students(id)
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS mission_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                mission_id INTEGER NOT NULL,
                completed INTEGER DEFAULT 0,
                attempts INTEGER DEFAULT 0,
                hints_used INTEGER DEFAULT 0,
                xp_earned INTEGER DEFAULT 0,
                completed_at TEXT,
                UNIQUE(student_id, mission_id),
                FOREIGN KEY (student_id) REFERENCES students(id)
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS activity_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                activity_type TEXT NOT NULL,
                description TEXT NOT NULL,
                xp_earned INTEGER DEFAULT 0,
                created_at TEXT NOT NULL,
                FOREIGN KEY (student_id) REFERENCES students(id)
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS achievements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                achievement_name TEXT NOT NULL,
                unlocked_at TEXT NOT NULL,
                UNIQUE(student_id, achievement_name),
                FOREIGN KEY (student_id) REFERENCES students(id)
            )
        """)
        connection.execute("""
            CREATE TABLE IF NOT EXISTS attempt_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                mission_id INTEGER NOT NULL,
                attempt_number INTEGER NOT NULL,
                success INTEGER NOT NULL,
                time_taken REAL DEFAULT 0,
                hints_used INTEGER DEFAULT 0,
                error_category TEXT,
                mission_difficulty TEXT,
                created_at TEXT NOT NULL,
                FOREIGN KEY (student_id) REFERENCES students(id)
            )
        """)

        connection.commit()


def register_student(full_name, username, password, experience):
    """Register a new student account."""

    full_name = full_name.strip()
    username = username.strip().lower()

    if not full_name or not username or not password:
        return False, "Please complete all required fields."

    if len(username) < 3:
        return False, "Username must contain at least 3 characters."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    salt, password_hash = hash_password(password)

    try:
        with get_connection() as connection:
            connection.execute(
                """
                INSERT INTO students (
                    full_name,
                    username,
                    password_salt,
                    password_hash,
                    python_experience,
                    created_at
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    full_name,
                    username,
                    salt,
                    password_hash,
                    experience,
                    get_current_time(),
                ),
            )

        return True, "Account created successfully!"

    except sqlite3.IntegrityError:
        return False, "This username is already taken."


def authenticate_student(username, password):
    """Verify student login credentials."""

    username = username.strip().lower()

    with get_connection() as connection:
        student = connection.execute(
            "SELECT * FROM students WHERE username = ?",
            (username,),
        ).fetchone()

    if student is None:
        return None

    salt = bytes.fromhex(student["password_salt"])
    _, entered_hash = hash_password(password, salt)

    if not hmac.compare_digest(
        entered_hash,
        student["password_hash"],
    ):
        return None

    return dict(student)


def get_student(student_id):
    """Retrieve a student's profile."""

    with get_connection() as connection:
        student = connection.execute(
            """
            SELECT id, full_name, username,
                   python_experience, created_at
            FROM students
            WHERE id = ?
            """,
            (student_id,),
        ).fetchone()

    return dict(student) if student else None


def save_assessment(
    student_id,
    score,
    total_questions,
    skill_level,
    answers_json,
):
    """Save an assessment attempt."""

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO assessment_results (
                student_id,
                score,
                total_questions,
                skill_level,
                answers_json,
                completed_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                student_id,
                score,
                total_questions,
                skill_level,
                answers_json,
                get_current_time(),
            ),
        )

        connection.commit()


def get_assessment_history(student_id):
    """Retrieve all assessment attempts for a student."""

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT *
            FROM assessment_results
            WHERE student_id = ?
            ORDER BY completed_at DESC
            """,
            (student_id,),
        ).fetchall()

    return [dict(row) for row in rows]


def record_activity(
    student_id,
    activity_type,
    description,
    xp_earned=0,
):
    """Save an activity in the student's history."""

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO activity_history (
                student_id,
                activity_type,
                description,
                xp_earned,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                student_id,
                activity_type,
                description,
                xp_earned,
                get_current_time(),
            ),
        )

        connection.commit()


def get_activity_history(student_id):
    """Retrieve a student's recent activities."""

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT *
            FROM activity_history
            WHERE student_id = ?
            ORDER BY created_at DESC
            """,
            (student_id,),
        ).fetchall()

    return [dict(row) for row in rows]

def record_attempt(
    student_id,
    mission_id,
    attempt_number,
    success,
    time_taken=0,
    hints_used=0,
    error_category=None,
    mission_difficulty="Easy",
):
    """Save an individual student mission attempt."""

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO attempt_history (
                student_id,
                mission_id,
                attempt_number,
                success,
                time_taken,
                hints_used,
                error_category,
                mission_difficulty,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                student_id,
                mission_id,
                attempt_number,
                int(success),
                time_taken,
                hints_used,
                error_category,
                mission_difficulty,
                get_current_time(),
            ),
        )
        connection.commit()


def get_attempt_history(student_id):
    """Retrieve all attempts belonging to one student."""

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT *
            FROM attempt_history
            WHERE student_id = ?
            ORDER BY created_at DESC
            """,
            (student_id,),
        ).fetchall()

    return [dict(row) for row in rows]

def get_student_progress(student_id):
    """Get the complete saved progress for one student."""

    with get_connection() as connection:

        completed_rows = connection.execute(
            """
            SELECT mission_id
            FROM mission_progress
            WHERE student_id = ? AND completed = 1
            """,
            (student_id,),
        ).fetchall()

        xp_row = connection.execute(
            """
            SELECT COALESCE(SUM(xp_earned), 0) AS total_xp
            FROM mission_progress
            WHERE student_id = ?
            """,
            (student_id,),
        ).fetchone()

        attempt_rows = connection.execute(
            """
            SELECT mission_id, COUNT(*) AS total_attempts
            FROM attempt_history
            WHERE student_id = ?
            GROUP BY mission_id
            """,
            (student_id,),
        ).fetchall()

        hint_rows = connection.execute(
            """
            SELECT mission_id, hints_used
            FROM mission_progress
            WHERE student_id = ?
            """,
            (student_id,),
        ).fetchall()

    return {
        "total_xp": xp_row["total_xp"],
        "completed_missions": [
            row["mission_id"] for row in completed_rows
        ],
        "attempts": {
            row["mission_id"]: row["total_attempts"]
            for row in attempt_rows
        },
        "hints_used": {
            row["mission_id"]: row["hints_used"]
            for row in hint_rows
        },
    }


def complete_student_mission(student_id, mission_id, xp_reward):
    """Complete a mission and award XP only once."""

    with get_connection() as connection:

        connection.execute(
            """
            INSERT OR IGNORE INTO mission_progress (
                student_id, mission_id
            )
            VALUES (?, ?)
            """,
            (student_id, mission_id),
        )

        cursor = connection.execute(
            """
            UPDATE mission_progress
            SET completed = 1,
                xp_earned = ?
            WHERE student_id = ?
              AND mission_id = ?
              AND completed = 0
            """,
            (xp_reward, student_id, mission_id),
        )

        connection.commit()

        return cursor.rowcount == 1


def record_student_hint(student_id, mission_id):
    """Save a hint usage for a particular student."""

    with get_connection() as connection:

        connection.execute(
            """
            INSERT INTO mission_progress (
                student_id, mission_id, hints_used
            )
            VALUES (?, ?, 1)

            ON CONFLICT(student_id, mission_id)
            DO UPDATE SET
                hints_used = hints_used + 1
            """,
            (student_id, mission_id),
        )

        connection.commit()
