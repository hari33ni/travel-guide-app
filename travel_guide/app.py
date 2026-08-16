from flask import Flask, render_template, request, redirect, url_for, session
import secrets

app = Flask(__name__)

# Generate a secret key for Flask sessions
app.secret_key = secrets.token_hex(32)


# -------------------------
# HOME PAGE
# -------------------------
@app.route("/")
def home():

    # Check whether the user is logged in
    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("home.html")


# -------------------------
# LOGIN
# -------------------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        # Simple login for testing
        if email == "user@gmail.com" and password == "12345":

            # Store user information in session
            session["user_id"] = 1
            session["user_email"] = email

            return redirect(url_for("home"))

        return "Invalid email or password"

    return render_template("login.html")


# -------------------------
# LOGOUT
# -------------------------
@app.route("/logout")
def logout():

    # Remove all login/session information
    session.clear()

    # Redirect user to login page
    return redirect(url_for("login"))


# -------------------------
# RUN APPLICATION
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)