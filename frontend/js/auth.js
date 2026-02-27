function updateUI() {
    const token = localStorage.getItem('access_token');
    const loginLink = document.getElementById('login-link');
    const registerLink = document.getElementById('register-link');
    const dashboardLink = document.getElementById('dashboard-link');
    const logoutBtn = document.getElementById('logout-btn');

    if (token) {
        if (loginLink) loginLink.style.display = 'none';
        if (registerLink) registerLink.style.display = 'none';
        if (dashboardLink) dashboardLink.style.display = 'inline';
        if (logoutBtn) logoutBtn.style.display = 'inline';
    } else {
        if (loginLink) loginLink.style.display = 'inline';
        if (registerLink) registerLink.style.display = 'inline';
        if (dashboardLink) dashboardLink.style.display = 'none';
        if (logoutBtn) logoutBtn.style.display = 'none';
    }
}

async function login(email, password) {
    try {
        const data = await apiRequest('accounts/login/', 'POST', { email, password }, false);
        if (data.access) {
            localStorage.setItem('access_token', data.access);
            localStorage.setItem('refresh_token', data.refresh);
            window.location.href = 'dashboard.html';
        } else {
            alert('Login failed: ' + JSON.stringify(data));
        }
    } catch (error) {
        alert('An error occurred during login');
    }
}

async function register(email, full_name, password, role) {
    try {
        const data = await apiRequest('accounts/register/', 'POST', { email, full_name, password, role }, false);
        if (data.id) {
            alert('Registration successful! Please login.');
            window.location.href = 'login.html';
        } else {
            alert('Registration failed: ' + JSON.stringify(data));
        }
    } catch (error) {
        alert('An error occurred during registration');
    }
}

if (document.getElementById('logout-btn')) {
    document.getElementById('logout-btn').addEventListener('click', (e) => {
        e.preventDefault();
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        window.location.href = 'index.html';
    });
}
