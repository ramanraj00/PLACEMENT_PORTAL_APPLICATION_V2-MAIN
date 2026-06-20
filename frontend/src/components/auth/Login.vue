<template>
  <div class="auth-container">
    <div class="auth-background"></div>

    <div class="auth-content">
      <div class="auth-card">
        <div class="auth-logo">
          <div class="logo-circle">
            <i class="bi bi-person-fill-lock"></i>
          </div>
        </div>

        <div v-if="!isRegister" class="auth-form">
          <h1 class="auth-title">Welcome Back</h1>
          <p class="auth-subtitle">Sign in to your account</p>

          <div v-if="loginError" class="alert-error">
            <i class="bi bi-exclamation-circle"></i>
            <span>{{ loginError }}</span>
            <button type="button" @click="loginError = ''" class="alert-close">
              <i class="bi bi-x"></i>
            </button>
          </div>

          <div v-if="loginSuccess" class="alert-success">
            <i class="bi bi-check-circle"></i>
            <span>{{ loginSuccess }}</span>
          </div>

          <form @submit.prevent="handleLogin" class="form-group">
            <div class="form-field">
              <label for="login-username">Email or Username</label>
              <div class="input-group">
                <i class="bi bi-person"></i>
                <input
                  type="text"
                  id="login-username"
                  v-model="loginForm.username"
                  placeholder="Enter email or username"
                  required
                  @input="loginError = ''"
                />
              </div>
            </div>

            <div class="form-field">
              <label for="login-password">Password</label>
              <div class="input-group">
                <i class="bi bi-lock"></i>
                <input
                  :type="showLoginPassword ? 'text' : 'password'"
                  id="login-password"
                  v-model="loginForm.password"
                  placeholder="Enter password"
                  required
                  @input="loginError = ''"
                />
                <button
                  type="button"
                  @click="showLoginPassword = !showLoginPassword"
                  class="toggle-password"
                  :title="showLoginPassword ? 'Hide' : 'Show'"
                >
                  <i :class="showLoginPassword ? 'bi bi-eye-slash' : 'bi bi-eye'"></i>
                </button>
              </div>
            </div>

            <div class="d-flex justify-content-between align-items-center my-1">
              <div class="form-checkbox m-0">
                <input
                  type="checkbox"
                  id="remember-me"
                  v-model="loginForm.rememberMe"
                />
                <label for="remember-me" class="ms-1">Remember me</label>
              </div>
              <a href="#" class="forgot-password-link m-0">Forgot password?</a>
            </div>

            <button type="submit" class="btn-submit" :disabled="isLoading">
              <span v-if="!isLoading">
                <i class="bi bi-arrow-right"></i> Sign In
              </span>
              <span v-else>
                <span class="spinner"></span> Processing...
              </span>
            </button>
          </form>

          <div class="auth-footer">
            <p class="m-0">Don't have an account? 
              <button
                type="button"
                @click="isRegister = true"
                class="switch-form-btn ms-1"
              >
                Register now
              </button>
            </p>
          </div>
        </div>

        <div v-else class="auth-form">
          <h1 class="auth-title">Create Account</h1>
          <p class="auth-subtitle">Join us today</p>

          <div v-if="registerError" class="alert-error">
            <i class="bi bi-exclamation-circle"></i>
            <span>{{ registerError }}</span>
            <button type="button" @click="registerError = ''" class="alert-close">
              <i class="bi bi-x"></i>
            </button>
          </div>

          <div v-if="registerSuccess" class="alert-success">
            <i class="bi bi-check-circle"></i>
            <span>{{ registerSuccess }}</span>
          </div>

          <form @submit.prevent="handleRegister" class="form-group">
            <div class="form-field">
              <label for="register-name">Full Name</label>
              <div class="input-group">
                <i class="bi bi-person"></i>
                <input
                  type="text"
                  id="register-name"
                  v-model="registerForm.fullName"
                  placeholder="Enter full name"
                  required
                  @input="registerError = ''"
                />
              </div>
            </div>

            <div class="form-field">
              <label for="register-email">Email</label>
              <div class="input-group">
                <i class="bi bi-envelope"></i>
                <input
                  type="email"
                  id="register-email"
                  v-model="registerForm.email"
                  placeholder="Enter email"
                  required
                  @input="registerError = ''"
                />
              </div>
            </div>

            <div class="form-field">
              <label for="register-username">Username</label>
              <div class="input-group">
                <i class="bi bi-at"></i>
                <input
                  type="text"
                  id="register-username"
                  v-model="registerForm.username"
                  placeholder="Choose username"
                  required
                  @input="registerError = ''"
                />
              </div>
            </div>

            <div class="form-field">
              <label for="register-password">Password</label>
              <div class="input-group">
                <i class="bi bi-lock"></i>
                <input
                  :type="showRegisterPassword ? 'text' : 'password'"
                  id="register-password"
                  v-model="registerForm.password"
                  placeholder="Minimum 6 characters"
                  required
                  @input="registerError = ''"
                />
                <button
                  type="button"
                  @click="showRegisterPassword = !showRegisterPassword"
                  class="toggle-password"
                  :title="showRegisterPassword ? 'Hide' : 'Show'"
                >
                  <i :class="showRegisterPassword ? 'bi bi-eye-slash' : 'bi bi-eye'"></i>
                </button>
              </div>
            </div>

            <div class="form-field">
              <label for="register-confirm">Confirm Password</label>
              <div class="input-group">
                <i class="bi bi-lock"></i>
                <input
                  :type="showRegisterConfirm ? 'text' : 'password'"
                  id="register-confirm"
                  v-model="registerForm.confirmPassword"
                  placeholder="Confirm password"
                  required
                  @input="registerError = ''"
                />
                <button
                  type="button"
                  @click="showRegisterConfirm = !showRegisterConfirm"
                  class="toggle-password"
                  :title="showRegisterConfirm ? 'Hide' : 'Show'"
                >
                  <i :class="showRegisterConfirm ? 'bi bi-eye-slash' : 'bi bi-eye'"></i>
                </button>
              </div>
            </div>

            <div class="form-checkbox">
              <input
                type="checkbox"
                id="agree-terms"
                v-model="registerForm.agreeTerms"
                required
              />
              <label for="agree-terms" class="ms-1">
                I agree to the
                <a href="#" class="terms-link">Terms and Conditions</a>
              </label>
            </div>

            <button type="submit" class="btn-submit" :disabled="isLoading">
              <span v-if="!isLoading">
                <i class="bi bi-check-circle"></i> Register
              </span>
              <span v-else>
                <span class="spinner"></span> Processing...
              </span>
            </button>
          </form>

          <div class="auth-footer">
            <p class="m-0">Already have an account?
              <button
                type="button"
                @click="isRegister = false"
                class="switch-form-btn ms-1"
              >
                Sign in here
              </button>
            </p>
          </div>
        </div>
      </div>

      <div class="auth-info">
        <p>&copy; 2026 Placement Portal. All rights reserved.</p>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'AuthComponent',
  data() {
    return {
      isRegister: false,
      isLoading: false,
      showLoginPassword: false,
      showRegisterPassword: false,
      showRegisterConfirm: false,
      loginForm: { username: '', password: '', rememberMe: false },
      loginError: '',
      loginSuccess: '',
      registerForm: { fullName: '', email: '', username: '', password: '', confirmPassword: '', agreeTerms: false },
      registerError: '',
      registerSuccess: '',
    }
  },
  methods: {
    async handleLogin() {
      this.loginError = ''
      this.loginSuccess = ''
      if (!this.loginForm.username.trim() || !this.loginForm.password.trim()) {
        this.loginError = 'All fields are required'
        return
      }
      this.isLoading = true
      try {
        const response = await axios.post('http://localhost:5000/api/login', {
          username: this.loginForm.username,
          password: this.loginForm.password,
        }, { timeout: 10000 })

        if (response.data?.data?.access_token) {
          localStorage.setItem('token', response.data.data.access_token)
          if (this.loginForm.rememberMe) localStorage.setItem('username', this.loginForm.username)
          this.loginSuccess = 'Login successful! Redirecting...'
          setTimeout(() => { this.$emit('logged-in') }, 1500)
        }
      } catch (error) {
        this.loginError = error.response?.data?.message || 'Invalid credentials'
      } finally { this.isLoading = false }
    },
    async handleRegister() {
      this.registerError = ''
      this.registerSuccess = ''
      if (this.registerForm.password !== this.registerForm.confirmPassword) {
        this.registerError = 'Passwords do not match'
        return
      }
      this.isLoading = true
      try {
        const response = await axios.post('http://localhost:5000/api/register', {
          fullName: this.registerForm.fullName,
          email: this.registerForm.email,
          username: this.registerForm.username,
          password: this.registerForm.password,
        }, { timeout: 10000 })

        if (response.data?.data?.access_token) {
          localStorage.setItem('token', response.data.data.access_token)
          this.registerSuccess = 'Registration successful! Redirecting...'
          setTimeout(() => { this.$emit('logged-in') }, 1500)
        }
      } catch (error) {
        this.registerError = error.response?.data?.message || 'Registration failed'
      } finally { this.isLoading = false }
    }
  }
}
</script>

<style scoped>
:root {
  --primary-color: #3b82f3;
  --primary-dark: #1d4ed6;
  --secondary-color: #8b5cf3;
  --danger-color: #ef444;
  --success-color: #10b981;
  --light-bg: #f8fafc;
  --border-color: #e2e8f0;
  --text-dark: #1f2937;
  --text-muted: #6b7280;
  --card-bg: rgba(255, 255, 255, 0.98);
}

/* ===== Main Container (No Global Scroll) ===== */
/* ===== Main Container (Scroll Lock) ===== */
.auth-container {
  position: fixed;            /* Pure page par container ko lock karne ke liye */
  top: 0;
  left: 0;
  width: 100vw;               /* Exact viewport width */
  height: 100vh;              /* Exact viewport height */
  margin: 0;
  padding: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;           /* Kisi bhi tarah ka scroll (niche ya side me) block karne ke liye */
  z-index: 1;
}

/* ===== Background (Fixed & Locked) ===== */
.auth-background {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
  z-index: 0;
  pointer-events: none;       /* Taaki background clicks ko interfere na kare */
}

/* ===== Content Layer ===== */
.auth-content {
  position: relative;
  z-index: 1;
  width: 100%;
  max-width: 650px; /* Horizontally increased */
  padding: 1rem;
  display: flex;
  flex-direction: column;
  align-items: center;
}

/* ===== Updated Card (Wider & Square Corners with subtle radius) ===== */
.auth-card {
  width: 100%;
  background: var(--card-bg);
  backdrop-filter: blur(20px);
  border-radius: 6px; /* Chote, classy square corners */
  border: 1px solid #d1d5db;
  padding: 2.5rem 3rem; /* Dynamic padding for wider perspective */
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
  animation: slideUp 0.5s ease-out;
  overflow: hidden; /* Scroll components clean inside layout */
}

.auth-logo {
  text-align: center;
  margin-bottom: 1.25rem;
}

.logo-circle {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2rem;
  color: black;
  margin: 0 auto;
}

.auth-form {
  width: 100%;
}

.auth-title {
  font-size: 1.6rem;
  font-weight: 700;
  color: var(--text-dark);
  margin-bottom: 0.25rem;
  text-align: center;
}

.auth-subtitle {
  font-size: 0.9rem;
  color: var(--text-muted);
  text-align: center;
  margin-bottom: 1.5rem;
}

/* ===== Form Structure ===== */
.form-group {
  display: flex;
  flex-direction: column;
  gap: 1.1rem;
}

.form-field {
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}

.form-field label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-dark);
}

.input-group {
  position: relative;
  display: flex;
  align-items: center;
  background-color: var(--light-bg);
  border: 1px solid var(--border-color);
  border-radius: 6px;
  padding: 0 0.9rem;
  height: 46px;
}

.input-group input {
  flex: 1;
  border: none;
  background: transparent;
  outline: none;
  font-size: 0.95rem;
  color: var(--text-dark);
}

.input-group i {
  color: var(--text-muted);
  margin-right: 0.6rem;
}

.toggle-password {
  background: none;
  border: none;
  color: var(--text-muted);
  cursor: pointer;
}

/* ===== Checkbox and Links ===== */
.form-checkbox {
  display: flex;
  align-items: center;
}

.form-checkbox input {
  accent-color: var(--primary-color);
}

.forgot-password-link, .terms-link {
  color: var(--primary-color);
  text-decoration: none;
  font-size: 0.85rem;
  font-weight: 500;
}

.forgot-password-link:hover, .terms-link:hover {
  text-decoration: underline;
}

/* ===== CTA Button ===== */
.btn-submit {
  width: 100%;
  padding: 0.85rem;
  background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
  color: black;
  border: none;
  border-radius: 6px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: opacity 0.2s;
}

.btn-submit:hover {
  opacity: 0.95;
}

.auth-footer {
  text-align: center;
  margin-top: 1.5rem;
  padding-top: 1rem;
  border-top: 1px solid var(--border-color);
}

.switch-form-btn {
  background: none;
  border: none;
  color: var(--primary-color);
  font-weight: 600;
  cursor: pointer;
}

.auth-info {
  margin-top: 1.5rem;
  font-size: 0.8rem;
  color: var(--text-muted);
}

/* ===== Alerts ===== */
.alert-error, .alert-success {
  display: flex;
  align-items: center;
  padding: 0.75rem;
  border-radius: 6px;
  margin-bottom: 1rem;
  font-size: 0.85rem;
}
.alert-error { background: rgba(239, 68, 68, 0.1); color: var(--danger-color); }
.alert-success { background: rgba(16, 185, 129, 0.1); color: var(--success-color); }
.alert-close { margin-left: auto; background: none; border: none; color: inherit; }

@keyframes slideUp {
  from { opacity: 0; transform: translateY(15px); }
  to { opacity: 1; transform: translateY(0); }
}

/* Responsive adjustments */
@media (max-width: 768px) {
  .auth-content { max-width: 90%; }
  .auth-card { padding: 2rem; }
}
</style>