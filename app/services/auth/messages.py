"""Client-facing authentication messages, kept generic to avoid account enumeration."""

INVALID_CREDENTIALS = "Invalid email or password"
INVALID_CODE = "The code is invalid or has expired"
INVALID_SESSION = "Your session is invalid or has expired"
SIGNUP_CODE_SENT = "If the details are valid, a verification code has been sent to the email"
LOGIN_CODE_SENT = "A sign-in code has been sent to your email"
RESET_CODE_SENT = "If an account exists for that email, a reset code has been sent"
UNVERIFIED_ACCOUNT = "Please verify your email before signing in"
