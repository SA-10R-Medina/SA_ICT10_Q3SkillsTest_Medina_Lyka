from pyscript import document
import re

# only thing that works
SECRET_USERNAME = "Lykalykalyka"
SECRET_PASSWORD = "IamLyka"

click = 0 

def _clear(el_id: str):
    """Set innerHTML to '' if the element exists."""
    el = document.getElementById(el_id)
    if el:
        el.innerHTML = ""

# reset
def reset_ui():
    _clear("output")
    _clear("secret-note")
    _clear("found-it")

# pass "conditions"
def password_is_ok(pwd: str) -> list[str]:
    msgs = []

    if len(pwd) < 10:
        msgs.append("Password too short (need ≥10 characters).")
    if not re.search(r"[A-Za-z]", pwd):
        msgs.append("Password needs at least one letter.")
    if not re.search(r"\d", pwd):
        msgs.append("Password needs at least one number.")
    if not re.search(r"[!@#$%^&*]", pwd):
        msgs.append("Password needs a special character (!@#$%^&*).")
    if " " in pwd:
        msgs.append("Password must not contain spaces.")
    if re.search(r"password", pwd, re.I):
        msgs.append("Password cannot contain the word “password”.")
    if re.search(r"(.)\1\1", pwd):
        msgs.append("No three identical characters in a row.")
    if not (re.search(r"[A-Z]", pwd) and re.search(r"[a-z]", pwd)):
        msgs.append("Need both upper‑and lower‑case letters.")
    if pwd and pwd[-1].isdigit():
        msgs.append("Password cannot end with a number.")
    if len(set(filter(str.isdigit, pwd))) < 2:
        msgs.append("Use at least two different numbers.")
    if len(set(filter(str.isalpha, pwd))) < 2:
        msgs.append("Use at least two different letters.")
    if any(seq in pwd.lower() for seq in ["qwe","asd","zxc","123","456","789"]):
        msgs.append("Avoid simple keyboard patterns (e.g., 123, qwe).")
    if not re.search(r"[\U0001F600-\U0001F64F]", pwd):
        msgs.append("Add at least one emoji (😀).")
    return msgs

def username_is_ok(name: str) -> list[str]:
    msgs = []

    # when empty
    if not name:
        msgs.append("Username cannot be empty.")
        return msgs

    if len(name) < 7:
        msgs.append(f"Username needs ≥7 characters (add {7 - len(name)} more).")
    if " " in name:
        msgs.append("Username must not contain spaces.")
    if not name[0].isalpha():
        msgs.append("Username must begin with a letter.")
    if re.search(r"[_-]{2,}", name):
        msgs.append("No consecutive '_' or '-' allowed.")
    if name[-1].isdigit():
        msgs.append("Username cannot end with a number.")
    if not re.search(r"[A-Z]", name):
        msgs.append("Add at least one uppercase letter.")
    if re.search(r"admin", name, re.I):
        msgs.append("Username cannot contain “admin”.")
    if len(set(filter(str.isalpha, name))) < 2:
        msgs.append("Use at least two different letters.")
    return msgs

# button
def account_creation(_):
    global click

    # reset
    reset_ui()

    # count click
    click += 1
    if click >= 3:
        click = 0
        document.getElementById("output").innerHTML = (
            '<div class="alert alert-info">'
            '<strong>WOAAAHHHHH</strong> '
            'You found me! '
            'Check in my file to find the user and pass'
            '</div>'
        )
        return

    # values
    username_el = document.getElementById("username")
    password_el = document.getElementById("password")
    output_el   = document.getElementById("output")
    if not (username_el and password_el and output_el):
        return

    username = username_el.value.strip()
    password = password_el.value

    # success
    if username == SECRET_USERNAME and password == SECRET_PASSWORD:
        output_el.innerHTML = (
            '<div class="alert alert-success">Done! You have an account now!</div>'
        )
        document.getElementById("found-it").innerHTML = (
            '<div class="alert alert-primary">'
            '<strong>Congratulations!</strong> You got it right!'
            '</div>'
        )
        username_el.value = ""
        password_el.value = ""
        _clear("secret-note")
        return

    # not my login
    errors = []
    errors.extend(username_is_ok(username))
    errors.extend(password_is_ok(password))
    if username.lower() in password.lower():
        errors.append("Password must not contain the username.")

    if errors:
        output_el.innerHTML = "".join(
            f'<div class="alert alert-danger">{msg}</div>' for msg in errors
        )
        return

    # valid but not our pair
    output_el.innerHTML = (
        '<div class="alert alert-danger">oopsie, how you do that</div>'
    )