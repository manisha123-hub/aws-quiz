
<!DOCTYPE html>
<html>
<head>
    <title>AWS Quiz - Login</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>

    <div class="container">

        <h1>Welcome Back!</h1>
        <p>Login to continue your AWS practice.</p>

        {% with messages = get_flashed_messages() %}
            {% for message in messages %}
                <p class="message">{{ message }}</p>
            {% endfor %}
        {% endwith %}

        <form method="POST" action="{{ url_for('login') }}">

            <label>Email</label>
            <input type="email" name="email" placeholder="Enter email" required>

            <label>Password</label>
            <input type="password" name="password" placeholder="Enter password" required>

            <button type="submit">Login</button>

        </form>

        <p>Don't have an account?
            <a href="{{ url_for('register') }}">Create account</a>
        </p>

    </div>

</body>
</html>

