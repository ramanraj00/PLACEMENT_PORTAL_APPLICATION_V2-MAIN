<template>
  <!-- Full Screen Viewport-Locked Main Background (No Scrolling Allowed) -->
  <div class="container-fluid vh-100 d-flex align-items-center justify-content-center bg-gradient-premium m-0 p-3 overflow-hidden-container">
    <div class="w-100" style="max-width: 440px;">
      
      <!-- Square Shaped Glassmorphism Main Card with Custom Border and Border Radius -->
      <div class="card shadow-lg login-card p-4 p-sm-5 d-flex flex-column justify-content-center square-form">
        
        <!-- Header Section (Admin Dark Theme) -->
        <div class="text-center mb-4">
          <div class="login-icon-box mx-auto mb-3 shadow-sm">
            <i class="bi bi-shield-lock-fill text-dark fs-2"></i>
          </div>
          <h2 class="fw-bold text-dark m-0 tracking-wide fs-3">Admin Control</h2>
          <p class="text-muted small mt-1 mb-0">Authorized access credentials only</p>
        </div>

        <!-- Error Alert Banner -->
        <div v-if="registerError" class="alert alert-danger d-flex align-items-center justify-content-between border-0 rounded-3 mb-3 py-2 px-3 animate-fade" role="alert">
          <div class="d-flex align-items-center gap-2 small fw-medium">
            <i class="bi bi-exclamation-circle-fill fs-5"></i>
            <span>{{ registerError }}</span>
          </div>
          <button type="button" @click="registerError = ''" class="btn-close small shadow-none" aria-label="Close"></button>
        </div>

        <!-- Success Alert Banner -->
        <div v-if="registerSuccess" class="alert alert-success d-flex align-items-center gap-2 border-0 rounded-3 mb-3 py-2 px-3 small fw-medium" role="alert">
          <i class="bi bi-check-circle-fill fs-5"></i>
          <span>{{ registerSuccess }}</span>
        </div>

        <!-- Admin Login Form Elements -->
        <form @submit.prevent="handleAdminLogin" class="row g-3">
          
          <!-- Admin Username -->
          <div class="col-12 form-floating">
            <input
              type="text"
              class="form-control custom-input"
              id="adminUsername"
              placeholder="Admin Username"
              v-model="form.username"
              required
              @input="registerError = ''"
            >
            <label for="adminUsername" class="text-muted ms-2">
              <i class="bi bi-person-badge-fill me-2"></i>Admin Username
            </label>
          </div>

          <!-- Password Visibility Toggle Input Wrapper -->
          <div class="col-12 position-relative form-floating">
            <input
              :type="showPassword ? 'text' : 'password'"
              class="form-control custom-input pe-5"
              id="adminPassword"
              placeholder="Password"
              v-model="form.password"
              required
              @input="registerError = ''"
            >
            <label for="adminPassword" class="text-muted ms-2">
              <i class="bi bi-lock-fill me-2"></i>Password
            </label>
            <button
              type="button"
              @click="showPassword = !showPassword"
              class="btn position-absolute end-0 top-50 translate-middle-y me-2 text-muted border-0 shadow-none py-1 px-2 z-3"
            >
              <i :class="showPassword ? 'bi bi-eye-slash-fill' : 'bi bi-eye-fill'"></i>
            </button>
          </div>

          <!-- Submit Button -->
          <div class="col-12 mt-4">
            <button
              class="btn btn-dark w-100 py-2.5 rounded-3 fw-semibold shadow text-uppercase tracking-wider btn-admin d-flex align-items-center justify-content-center gap-2"
              type="submit"
              :disabled="isLoading"
            >
              <template v-if="!isLoading">
                <i class="bi bi-patch-check-fill"></i> Secure Login
              </template>
              <template v-else>
                <span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span>
                <span>Verifying...</span>
              </template>
            </button>
          </div>

        </form>

        <!-- Navigation Back Link -->
        <div class="text-center border-top mt-4 pt-3">
          <a href="#" class="fw-semibold text-decoration-none back-link small hover-dark" @click.prevent="$router.push('/')">
            <i class="bi bi-arrow-left me-1"></i>Back to Portal Selection
          </a>
        </div>

      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: "AdminLogin",
  data() {
    return {
      form: {
        username: "",
        password: ""
      },
      isLoading: false,
      registerError: '',
      registerSuccess: '',
      showPassword: false
    };
  },
  methods: {
    handleAdminLogin() {
      this.registerError = '';

      if (this.form.username.trim().length < 3) {
        this.registerError = 'Admin username must be at least 3 characters';
        return;
      }
      if (this.form.password.length < 5) {
        this.registerError = 'Password must be at least 5 characters';
        return;
      }

      this.isLoading = true;

      setTimeout(() => {
        this.isLoading = false;
        this.registerSuccess = 'Access Granted! Loading...';
        
        localStorage.setItem('token', 'simulated_premium_admin_jwt_token_auth');

        setTimeout(() => {
          console.log("Admin logged in successfully");
        }, 1200);
      }, 1800);
    }
  }
};
</script>

<style scoped>
/* Strict Scroll-Prevention Guardrail rule */
.overflow-hidden-container {
  overflow: hidden !important;
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
}

/* Unified Premium Dark-Cyan Gradient background */
.bg-gradient-premium {
  background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
}

/* Glassmorphism Square Card Layout with custom border metrics */
.login-card {
  border-radius: 16px !important; /* Custom Border Radius */
  border: 1.5px solid rgba(255, 255, 255, 0.4) !important; /* Custom Card Border */
  background: rgba(255, 255, 255, 0.96);
  backdrop-filter: blur(12px);
}

/* Forces structural aspect ratio box proportions on mid-to-large displays */
@media (min-width: 576px) {
  .square-form {
    aspect-ratio: 1 / 1;
  }
}

/* Icon Container in Header */
.login-icon-box {
  width: 55px;
  height: 55px;
  background-color: #f1f5f9;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 12px;
}

/* Modern Input Design */
.custom-input {
  border: 1.5px solid #e2e8f0 !important;
  border-radius: 10px !important;
  background-color: #f8fafc !important;
  transition: all 0.2s ease-in-out;
}
.custom-input:focus {
  background-color: #ffffff !important;
  border-color: #1e293b !important;
  box-shadow: 0 0 0 4px rgba(30, 41, 59, 0.12) !important;
}

/* Premium Dark Button Layout */
.btn-admin {
  transition: all 0.2s ease;
  background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
  border: none;
}
.btn-admin:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 6px 15px rgba(15, 23, 42, 0.3) !important;
  filter: brightness(1.2);
}
.btn-admin:active:not(:disabled) {
  transform: translateY(1px);
}

/* Styling for the navigation links */
.back-link {
  color: #64748b;
  transition: color 0.2s ease;
}
.back-link:hover {
  color: #1e293b;
}

.tracking-wide {
  letter-spacing: 0.5px;
}

.animate-fade {
  animation: fadeIn 0.2s ease-out-in;
}
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}
</style>