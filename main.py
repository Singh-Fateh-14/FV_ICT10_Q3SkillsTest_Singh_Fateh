from pyscript import document

def verify_account(event):
    # Fetch user data from the UI
    username = document.querySelector("#user_input").value
    password = document.querySelector("#pass_input").value
    log = document.querySelector("#feedback-log")
    
    # Validation container
    issues = []

    # Check 1: Username must be at least 7 characters
    if len(username) < 7:
        issues.append("Username requires at least 7 characters.")

    # Check 2: Password must be at least 10 characters long
    if len(password) < 10:
        issues.append("Password requires at least 10 characters.")
    
    # Check 3: Password must contain at least one letter
    if not any(c.isalpha() for c in password):
        issues.append("Password requires at least one letter.")
        
    # Check 4: Password must contain at least one number
    if not any(c.isdigit() for c in password):
        issues.append("Password requires at least one number.")

    # Conditional output display
    if not issues:
        log.innerHTML = '<span class="success-text">SUCCESS: ACCOUNT CREATED</span>'
    else:
        # Format the instruction messages for the user
        error_display = "<br>".join(issues)
        log.innerHTML = f'<span class="error-text">{error_display}</span>'

# Requirement: Logic includes correct indentation and functional comments.