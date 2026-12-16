 
from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)
 
import psycopg2
import os
 
from psycopg2.extras import RealDictCursor
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
 
 
# --------------------------------------------------
# 1. Flask Application Configuration
# --------------------------------------------------
 
app = Flask(__name__)
 
app.secret_key = os.environ["FLASK_SECRET_KEY"]
 
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
 
 
# --------------------------------------------------
# 2. Database Connection
# --------------------------------------------------
 
def get_db_connection():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        port=int(os.environ.get("DB_PORT", 5432))
    )
 
 
# --------------------------------------------------
# 3. Login Required Decorator
# --------------------------------------------------
 
def login_required(function):
 
    @wraps(function)
    def wrapper(*args, **kwargs):
 
        if "user_id" not in session:
            flash("Please login first.", "error")
            return redirect(url_for("login"))
 
        return function(*args, **kwargs)
 
    return wrapper
 
 
# --------------------------------------------------
# 4. Home / Root Route
# --------------------------------------------------
 
@app.route("/")
def index():
 
    if "user_id" in session:
        return redirect(url_for("home"))
 
    return redirect(url_for("login"))
 
 
# --------------------------------------------------
# 5. User Registration
# --------------------------------------------------
 
@app.route("/signup", methods=["GET", "POST"])
def signup():
 
    if request.method == "POST":
 
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
 
        if not all([name, email, username, password, confirm_password]):
            flash("All fields are required.", "error")
            return redirect(url_for("signup"))
 
        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return redirect(url_for("signup"))
 
        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "error")
            return redirect(url_for("signup"))
 
        password_hash = generate_password_hash(password)
 
        conn = None
 
        try:
            conn = get_db_connection()
 
            with conn.cursor() as cursor:
 
                cursor.execute(
                    """
                    INSERT INTO users
                    (name, email, username, password_hash)
                    VALUES (%s, %s, %s, %s)
                    """,
                    (name, email, username, password_hash)
                )
 
            conn.commit()
 
            flash("Account created successfully. Please login.", "success")
            return redirect(url_for("login"))
 
        except psycopg2.IntegrityError:
            if conn:
                conn.rollback()
 
            flash("Email or username already exists.", "error")
            return redirect(url_for("signup"))
 
        except psycopg2.Error:
            if conn:
                conn.rollback()
 
            app.logger.exception("Registration database error")
            flash("Unable to create account. Please try again.", "error")
            return redirect(url_for("signup"))
 
        finally:
            if conn:
                conn.close()
 
    return render_template("signup.html")
 
 
# --------------------------------------------------
# 6. User Login
# --------------------------------------------------
 
@app.route("/login", methods=["GET", "POST"])
def login():
 
    if request.method == "POST":
 
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
 
        conn = None
 
        try:
            conn = get_db_connection()
 
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
 
                cursor.execute(
                    """
                    SELECT id, name, email, username, password_hash
                    FROM users
                    WHERE username = %s OR email = %s
                    """,
                    (username, username.lower())
                )
 
                user = cursor.fetchone()
 
            if user and check_password_hash(
                user["password_hash"], password
            ):
 
                session.clear()
                session["user_id"] = user["id"]
 
                flash("Login successful!", "success")
                return redirect(url_for("home"))
 
            flash("Invalid username/email or password.", "error")
 
        except psycopg2.Error:
            app.logger.exception("Login database error")
            flash("Unable to login. Please try again.", "error")
 
        finally:
            if conn:
                conn.close()
 
    return render_template("login.html")
 
 
# --------------------------------------------------
# 7. Home Dashboard
# --------------------------------------------------
 
@app.route("/home")
@login_required
def home():
 
    conn = None
 
    try:
        conn = get_db_connection()
 
        with conn.cursor(cursor_factory=RealDictCursor) as cursor:
 
            cursor.execute(
                """
                SELECT id, name, email, username
                FROM users
                WHERE id = %s
                """,
                (session["user_id"],)
            )
 
            user = cursor.fetchone()
 
        if not user:
            session.clear()
            flash("User account not found. Please login again.", "error")
            return redirect(url_for("login"))
 
        return render_template("home.html", user=user)
 
    except psycopg2.Error:
        app.logger.exception("Home page database error")
        flash("Unable to load your dashboard.", "error")
        return redirect(url_for("login"))
 
    finally:
        if conn:
            conn.close()
 
 
# --------------------------------------------------
# 8. Profile View and Update
# --------------------------------------------------
 
@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
 
    conn = None
 
    try:
        conn = get_db_connection()
 
        if request.method == "POST":
 
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip().lower()
            username = request.form.get("username", "").strip()
 
            if not all([name, email, username]):
                flash("All fields are required.", "error")
                return redirect(url_for("profile"))
 
            try:
                with conn.cursor() as cursor:
 
                    cursor.execute(
                        """
                        UPDATE users
                        SET name = %s,
                            email = %s,
                            username = %s
                        WHERE id = %s
                        """,
                        (
                            name,
                            email,
                            username,
                            session["user_id"]
                        )
                    )
 
                    if cursor.rowcount == 0:
                        conn.rollback()
                        session.clear()
                        flash("User account not found. Please login again.", "error")
                        return redirect(url_for("login"))
 
                conn.commit()
 
                flash("Profile updated successfully!", "success")
                return redirect(url_for("home"))
 
            except psycopg2.IntegrityError:
                conn.rollback()
                flash("Email or username is already in use.", "error")
                return redirect(url_for("profile"))
 
        with conn.cursor(cursor_factory=RealDictCursor) as cursor:
 
            cursor.execute(
                """
                SELECT id, name, email, username
                FROM users
                WHERE id = %s
                """,
                (session["user_id"],)
            )
 
            user = cursor.fetchone()
 
        if not user:
            session.clear()
            flash("User account not found. Please login again.", "error")
            return redirect(url_for("login"))
 
        return render_template("profile.html", user=user)
 
    except psycopg2.Error:
        if conn:
            conn.rollback()
 
        app.logger.exception("Profile database error")
        flash("Unable to process your profile. Please try again.", "error")
        return redirect(url_for("home"))
 
    finally:
        if conn:
            conn.close()
 
 
# --------------------------------------------------
# 9. User Logout
# --------------------------------------------------
 
@app.route("/logout")
@login_required
def logout():
 
    session.clear()
 
    flash("You have been logged out successfully.", "success")
 
    return redirect(url_for("login"))
 
 
# --------------------------------------------------
# 10. Health Check Endpoint
# --------------------------------------------------
 
@app.route("/health")
def health():
 
    return jsonify({
        "status": "healthy"
    })
 
 
# --------------------------------------------------
# 11. Database Test Endpoint
# --------------------------------------------------
 
@app.route("/db-test")
def db_test():
 
    conn = None
 
    try:
        conn = get_db_connection()
 
        with conn.cursor() as cursor:
 
            cursor.execute("SELECT version();")
            result = cursor.fetchone()
 
        return jsonify({
            "database": "connected",
            "version": result[0]
        })
 
    except Exception:
        app.logger.exception("Database connection test failed")
 
        return jsonify({
            "database": "connection failed"
        }), 500
 
    finally:
        if conn:
            conn.close()


# --------------------------------------------------
# 12. Run Flask Application
# --------------------------------------------------

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )

