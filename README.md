<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - Employee Career Guidance Expert System</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.0/font/bootstrap-icons.css">
    <style>
        :root {
            --primary-color: #4361ee;
            --secondary-color: #3f37c9;
            --accent-color: #7209b7;
            --success-color: #06ffa5;
            --warning-color: #ffbe0b;
            --danger-color: #fb5607;
            --light-color: #f8f9fa;
            --dark-color: #212529;
            --gray-color: #6c757d;
            --admin-color: #6f42c1;
            --border-radius: 16px;
            --transition: all 0.3s ease;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            position: relative;
            overflow-x: hidden;
        }

        body::before {
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.05'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
            z-index: 0;
        }

        /* Header Styles */
        header {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            color: white;
            padding: 1.5rem 0;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
            position: relative;
            z-index: 1;
        }

        .brand {
            font-weight: 700;
            font-size: 1.8rem;
            display: flex;
            align-items: center;
            justify-content: center;
            text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        }

        .brand i {
            margin-right: 15px;
            font-size: 2.2rem;
        }

        /* Main Content Styles */
        main {
            flex: 1;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 2rem 0;
            position: relative;
            z-index: 1;
        }

        /* Login Container Styles */
        .login-container {
            max-width: 1200px;
            width: 100%;
            margin: 0 auto;
            display: flex;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2);
            border-radius: var(--border-radius);
            overflow: hidden;
            background: white;
        }

        .login-left {
            flex: 1;
            background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
            color: white;
            padding: 3rem;
            display: flex;
            flex-direction: column;
            justify-content: center;
            position: relative;
            overflow: hidden;
        }

        .login-left::before {
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.05'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
        }

        .login-left-content {
            position: relative;
            z-index: 1;
        }

        .login-right {
            flex: 1;
            padding: 3rem;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }

        .login-left h2 {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 1.5rem;
            line-height: 1.2;
        }

        .login-left p {
            font-size: 1.1rem;
            opacity: 0.9;
            margin-bottom: 2rem;
            line-height: 1.6;
        }

        .features-list {
            list-style: none;
            padding: 0;
        }

        .features-list li {
            display: flex;
            align-items: center;
            margin-bottom: 1rem;
            font-size: 1.1rem;
        }

        .features-list i {
            margin-right: 1rem;
            font-size: 1.2rem;
        }

        /* Login Form Styles */
        .login-header {
            text-align: center;
            margin-bottom: 2rem;
        }

        .login-header h2 {
            font-weight: 700;
            margin-bottom: 0.5rem;
            color: var(--dark-color);
        }

        .login-header p {
            color: var(--gray-color);
            margin-bottom: 0;
        }

        /* User Type Toggle */
        .user-type-toggle {
            display: flex;
            margin-bottom: 2rem;
            border-radius: 50px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            background: var(--light-color);
        }

        .user-type-btn {
            flex: 1;
            padding: 0.75rem 1rem;
            text-align: center;
            background-color: transparent;
            border: none;
            cursor: pointer;
            transition: var(--transition);
            font-weight: 600;
            font-size: 0.95rem;
            position: relative;
            overflow: hidden;
        }

        .user-type-btn::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
            opacity: 0;
            transition: opacity 0.3s ease;
            z-index: 0;
        }

        .user-type-btn.admin::before {
            background: linear-gradient(135deg, var(--admin-color) 0%, #8e5cc9 100%);
        }

        .user-type-btn.active::before {
            opacity: 1;
        }

        .user-type-btn.active {
            color: white;
        }

        .user-type-btn span {
            position: relative;
            z-index: 1;
        }

        /* Form Styles */
        .form-group {
            margin-bottom: 1.5rem;
            position: relative;
        }

        .form-control {
            border-radius: 10px;
            padding: 0.875rem 1.25rem;
            border: 2px solid #e0e0e0;
            transition: var(--transition);
            font-size: 1rem;
            background-color: #f8f9fa;
        }

        .form-control:focus {
            border-color: var(--primary-color);
            box-shadow: 0 0 0 0.25rem rgba(67, 97, 238, 0.1);
            background-color: white;
        }

        .form-label {
            font-weight: 600;
            color: var(--dark-color);
            margin-bottom: 0.75rem;
            font-size: 0.95rem;
            display: flex;
            align-items: center;
        }

        .form-label i {
            margin-right: 0.5rem;
            color: var(--primary-color);
        }

        /* Alert Styles */
        .alert {
            border-radius: 10px;
            border: none;
            padding: 1rem 1.25rem;
            margin-bottom: 1.5rem;
            animation: slideDown 0.3s ease;
        }

        @keyframes slideDown {
            from { opacity: 0; transform: translateY(-10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .alert-danger {
            background-color: rgba(251, 86, 7, 0.1);
            color: var(--danger-color);
            border-left: 4px solid var(--danger-color);
        }

        /* Checkbox Styles */
        .form-check {
            margin-bottom: 1.5rem;
        }

        .form-check-input {
            width: 1.2rem;
            height: 1.2rem;
            margin-top: 0.25rem;
            border: 2px solid #e0e0e0;
            border-radius: 4px;
        }

        .form-check-input:checked {
            background-color: var(--primary-color);
            border-color: var(--primary-color);
        }

        /* Button Styles */
        .btn {
            border-radius: 50px;
            padding: 0.875rem 1.5rem;
            font-weight: 600;
            transition: var(--transition);
            border: none;
            position: relative;
            overflow: hidden;
        }

        .btn-primary {
            background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
            box-shadow: 0 4px 15px rgba(67, 97, 238, 0.3);
        }

        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(67, 97, 238, 0.4);
        }

        .btn-admin {
            background: linear-gradient(135deg, var(--admin-color) 0%, #8e5cc9 100%);
            box-shadow: 0 4px 15px rgba(111, 66, 193, 0.3);
        }

        .btn-admin:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(111, 66, 193, 0.4);
        }

        /* Links Styles */
        .login-links {
            text-align: center;
            margin-top: 1.5rem;
        }

        .login-links p {
            margin-bottom: 0.5rem;
            color: var(--gray-color);
        }

        .login-links a {
            color: var(--primary-color);
            text-decoration: none;
            font-weight: 500;
            transition: var(--transition);
        }

        .login-links a:hover {
            color: var(--secondary-color);
            text-decoration: underline;
        }

        /* Footer Styles */
        footer {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            color: white;
            padding: 1.5rem 0;
            text-align: center;
            position: relative;
            z-index: 1;
        }

        /* Responsive Styles */
        @media (max-width: 991px) {
            .login-container {
                flex-direction: column;
                max-width: 500px;
                margin: 0 auto;
            }

            .login-left {
                padding: 2rem;
                min-height: auto;
            }

            .login-right {
                padding: 2rem;
            }

            .login-left h2 {
                font-size: 1.8rem;
            }
        }

        @media (max-width: 576px) {
            .brand {
                font-size: 1.5rem;
            }
            
            .login-left,
            .login-right {
                padding: 1.5rem;
            }
        }

        /* Additional Animations */
        .fade-in {
            animation: fadeIn 0.5s ease;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }

        /* Input Group Styles */
        .input-group {
            position: relative;
            margin-bottom: 1.5rem;
        }

        .input-group-text {
            background-color: transparent;
            border: 2px solid #e0e0e0;
            border-right: none;
            border-radius: 10px 0 0 10px;
            color: var(--gray-color);
        }

        .input-group .form-control {
            border-left: none;
            border-radius: 0 10px 10px 0;
        }

        .input-group:focus-within .input-group-text {
            border-color: var(--primary-color);
        }
    </style>
</head>
<body>
    <header>
        <div class="container">
            <div class="brand">
                <i class="bi bi-mortarboard-fill"></i>
                <span>Employee Career Guidance Expert System</span>
            </div>
        </div>
    </header>

    <main class="container">
        <div class="login-container fade-in">
            <div class="login-left">
                <div class="login-left-content">
                    <i class="bi bi-mortarboard-fill" style="font-size: 4rem; margin-bottom: 1.5rem;"></i>
                    <h2>Welcome to Career Guidance</h2>
                    <p>Unlock your potential with our personalized career assessment and guidance system.</p>
                    <ul class="features-list">
                        <li><i class="bi bi-check-circle-fill"></i> Personalized career recommendations</li>
                        <li><i class="bi bi-check-circle-fill"></i> Skills assessment and tracking</li>
                        <li><i class="bi bi-check-circle-fill"></i> Professional development resources</li>
                        <li><i class="bi bi-check-circle-fill"></i> Industry insights and trends</li>
                    </ul>
                </div>
            </div>
            <div class="login-right">
                <div class="login-header">
                    <h2 id="loginTitle">Employee Login</h2>
                    <p id="loginDescription">Access your personalized career assessment</p>
                </div>
                
                {% with messages = get_flashed_messages() %}
                    {% if messages %}
                        {% for message in messages %}
                            <div class="alert alert-danger">
                                <i class="bi bi-exclamation-triangle-fill me-2"></i>{{ message }}
                            </div>
                        {% endfor %}
                    {% endif %}
                {% endwith %}
                
                <!-- User Type Toggle -->
                <div class="user-type-toggle">
                    <button type="button" class="user-type-btn active" id="userBtn" onclick="toggleUserType('user')">
                        <span><i class="bi bi-person me-2"></i>Employee</span>
                    </button>
                    <button type="button" class="user-type-btn admin" id="adminBtn" onclick="toggleUserType('admin')">
                        <span><i class="bi bi-shield-lock me-2"></i>Admin</span>
                    </button>
                </div>
                
                <form id="loginForm" method="POST" action="{{ url_for('auth.login') }}">
                    <input type="hidden" name="user_type" id="userTypeInput" value="user">
                    <div class="form-group">
                        <label for="username" class="form-label">
                            <i class="bi bi-person-fill"></i>Username
                        </label>
                        <input type="text" class="form-control" id="username" name="username" required placeholder="Enter your username">
                    </div>
                    <div class="form-group">
                        <label for="password" class="form-label">
                            <i class="bi bi-lock-fill"></i>Password
                        </label>
                        <input type="password" class="form-control" id="password" name="password" required placeholder="Enter your password">
                    </div>
                    <div class="form-check">
                        <input type="checkbox" class="form-check-input" id="rememberMe">
                        <label class="form-check-label" for="rememberMe">Remember me</label>
                    </div>
                    <div class="d-grid gap-2">
                        <button type="submit" class="btn btn-primary" id="loginBtn">
                            <i class="bi bi-box-arrow-in-right me-2"></i>Login as Employee
                        </button>
                    </div>
                </form>
                
                <div class="login-links">
                    <p>Don't have an account? <a href="{{ url_for('auth.register') }}">Register here</a></p>
                    <p><a href="#">Forgot your password?</a></p>
                </div>
            </div>
        </div>
    </main>

    <footer>
        <div class="container">
            <p class="mb-0">&copy; 2023 Employee Career Guidance Expert System. All rights reserved.</p>
        </div>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        // Toggle between user and admin login
        function toggleUserType(type) {
            const userBtn = document.getElementById('userBtn');
            const adminBtn = document.getElementById('adminBtn');
            const userTypeInput = document.getElementById('userTypeInput');
            const loginTitle = document.getElementById('loginTitle');
            const loginDescription = document.getElementById('loginDescription');
            const loginBtn = document.getElementById('loginBtn');
            
            if (type === 'admin') {
                userBtn.classList.remove('active');
                adminBtn.classList.add('active');
                userTypeInput.value = 'admin';
                loginTitle.textContent = 'Admin Login';
                loginDescription.textContent = 'Access the admin dashboard';
                loginBtn.innerHTML = '<i class="bi bi-shield-lock me-2"></i>Login as Admin';
                loginBtn.className = 'btn btn-admin w-100';
            } else {
                userBtn.classList.add('active');
                adminBtn.classList.remove('active');
                userTypeInput.value = 'user';
                loginTitle.textContent = 'Employee Login';
                loginDescription.textContent = 'Access your personalized career assessment';
                loginBtn.innerHTML = '<i class="bi bi-box-arrow-in-right me-2"></i>Login as Employee';
                loginBtn.className = 'btn btn-primary w-100';
            }
        }
        
        // Add some interactive effects
        document.addEventListener('DOMContentLoaded', function() {
            // Add focus effects to form inputs
            const inputs = document.querySelectorAll('.form-control');
            inputs.forEach(input => {
                input.addEventListener('focus', function() {
                    this.parentElement.classList.add('focused');
                });
                input.addEventListener('blur', function() {
                    this.parentElement.classList.remove('focused');
                });
            });
            
            // Add hover effect to user type buttons
            const userButtons = document.querySelectorAll('.user-type-btn');
            userButtons.forEach(btn => {
                btn.addEventListener('mouseenter', function() {
                    if (!this.classList.contains('active')) {
                        this.style.transform = 'scale(1.05)';
                    }
                });
                btn.addEventListener('mouseleave', function() {
                    if (!this.classList.contains('active')) {
                        this.style.transform = 'scale(1)';
                    }
                });
            });
        });
    </script>
</body>
</html>
