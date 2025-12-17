from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = "guessing-game-secret"

@app.route("/", methods=["GET", "POST"])
def home():
    # Initialize session on first visit
    if "secret_number" not in session:
        session["secret_number"] = random.randint(1, 100)
        session["attempts"] = 0
        session["game_over"] = False

    message = ""
    user_number = None

    if request.method == "POST" and not session["game_over"]:
        raw_value = request.form.get("number")

        # 1️⃣ Empty check
        if not raw_value:
            message = "Please enter a number."
        else:
            try:
                user_number = int(raw_value)

                # 2️⃣ Range validation
                if user_number < 1 or user_number > 100:
                    message = "Number must be between 1 and 100."
                else:
                    session["attempts"] += 1

                    if user_number < session["secret_number"]:
                        message = "Too low lil Bro"
                    elif user_number > session["secret_number"]:
                        message = "Too high lil bro"
                    else:
                        message = "Wow What a Sigma!,You Wond"
                        session["game_over"] = True

            except ValueError:
                message = "Invalid input. Enter a valid number."

    return render_template(
        "index.html",
        message=message,
        number=user_number,
        attempts=session["attempts"],
        game_over=session["game_over"]
    )


@app.route("/restart", methods=["POST"])
def restart():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
