<template>
  <div class="container-fluid min-vh-100 d-flex align-items-center justify-content-center bg-gradient-premium py-5 px-3">
    <div class="w-100" style="max-width: 520px;">
      
      <div class="card border-0 shadow-lg register-card p-4 p-sm-5">
        
        <div class="text-center mb-4">
          <div class="logo-circle mx-auto mb-3 shadow-sm">
            <i class="bi bi-mortarboard-fill text-primary fs-2"></i>
          </div>
          <h2 class="fw-bold text-dark m-0 tracking-wide">Student Registration</h2>
          <p class="text-muted small mt-1">Join us by creating your academic account</p>
        </div>

        <div v-if="registerError" class="alert alert-danger d-flex align-items-center justify-content-between border-0 rounded-3 mb-4 py-2.5 px-3" role="alert">
          <div class="d-flex align-items-center gap-2 small fw-medium">
            <i class="bi bi-exclamation-circle-fill fs-5"></i>
            <span>{{ registerError }}</span>
          </div>
          <button type="button" @click="registerError = ''" class="btn-close small shadow-none" aria-label="Close"></button>
        </div>

        <div v-if="registerSuccess" class="alert alert-success d-flex align-items-center gap-2 border-0 rounded-3 mb-4 py-2.5 px-3 small fw-medium" role="alert">
          <i class="bi bi-check-circle-fill fs-5"></i>
          <span>{{ registerSuccess }}</span>
        </div>

        <form @submit.prevent="handleRegister" class="row g-3">
          
          <div class="col-12 form-floating">
            <input
              type="text"
              class="form-control custom-input"
              id="fullName"
              placeholder="Full Name"
              v-model="form.fullName"
              required
              @input="registerError = ''"
            />
            <label for="fullName" class="text-muted ms-2">
              <i class="bi bi-person-vcard me-2"></i>Full Name
            </label>
          </div>

          <div class="col-12 form-floating">
            <input
              type="tel"
              class="form-control custom-input"
              id="phone"
              placeholder="Phone Number"
              v-model="form.phone"
              pattern="[0-9+\-\s()]+"
              required
              @input="registerError = ''"
            />
            <label for="phone" class="text-muted ms-2">
              <i class="bi bi-telephone me-2"></i>Phone Number
            </label>
          </div>

          <div class="col-12 form-floating">
            <input
              type="email"
              class="form-control custom-input"
              id="email"
              placeholder="Email Address"
              v-model="form.email"
              required
              @input="registerError = ''"
            />
            <label for="email" class="text-muted ms-2">
              <i class="bi bi-envelope me-2"></i>Email Address
            </label>
          </div>

          <div class="col-12 form-floating">
            <input
              type="text"
              class="form-control custom-input"
              id="username"
              placeholder="Username"
              v-model="form.username"
              required
              @input="registerError = ''"
            />
            <label for="username" class="text-muted ms-2">
              <i class="bi bi-person-badge me-2"></i>Username
            </label>
          </div>

          <div class="col-12 position-relative form-floating">
            <input
              :type="showPassword ? 'text' : 'password'"
              class="form-control custom-input PE-5"
              id="password"
              placeholder="Password"
              v-model="form.password"
              required
              @input="registerError = ''"
            />
            <label for="password" class="text-muted ms-2">
              <i class="bi bi-lock me-2"></i>Password (Min. 6 chars)
            </label>
            <button
              type="button"
              @click="showPassword = !showPassword"
              class="btn position-absolute end-0 top-50 translate-middle-y me-2 text-muted border-0 shadow-none py-1 px-2"
            >
              <i :class="showPassword ? 'bi bi-eye-slash-fill' : 'bi bi-eye-fill'"></i>
            </button>
          </div>

          <div class="col-12 position-relative form-floating">
            <input
              :type="showConfirmPassword ? 'text' : 'password'"
              class="form-control custom-input PE-5"
              id="confirmPassword"
              placeholder="Confirm Password"
              v-model="form.confirmPassword"
              required
              @input="registerError = ''"
            />
            <label for="confirmPassword" class="text-muted ms-2">
              <i class="bi bi-lock-fill me-2"></i>Confirm Password
            </label>
            <button
              type="button"
              @click="showConfirmPassword = !showConfirmPassword"
              class="btn position-absolute end-0 top-50 translate-middle-y me-2 text-muted border-0 shadow-none py-1 px-2"
            >
              <i :class="showConfirmPassword ? 'bi bi-eye-slash-fill' : 'bi bi-eye-fill'"></i>
            </button>
          </div>

          <div class="col-12 mt-3">
            <div class="form-check d-flex align-items-center gap-2">
              <input
                type="checkbox"
                class="form-check-input custom-checkbox shadow-none pointer-cursor"
                id="agreeTerms"
                v-model="form.agreeTerms"
                required
              />
              <label class="form-check-label text-dark small pointer-cursor mb-0" for="agreeTerms">
                I agree to the <a href="#" class="text-primary fw-semibold text-decoration-none hover-underline">Terms and Conditions</a>
              </label>
            </div>
          </div>

          <div class="col-12 mt-4">
            <button type="submit" class="btn btn-primary w-100 py-2.5 rounded-3 fw-semibold shadow text-uppercase tracking-wider btn-register d-flex align-items-center justify-content-center gap-2" :disabled="isLoading">
              <template v-if="!isLoading">
                <i class="bi bi-check-circle-fill"></i> Register Student
              </template>
              <template v-else>
                <span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span>
                <span>Processing...</span>
              </template>
            </button>
          </div>
        </form>

        <div class="text-center border-top mt-4 pt-3">
          <p class="text-muted small mb-1">Already have an account?</p>
          <button type="button" @click="$emit('login-here')" class="btn btn-link text-primary p-0 fw-semibold text-decoration-none hover-underline small">
            Login here
          </button>
        </div>

      </div>

      <div class="text-center mt-4 text-white-50 small">
        <p>&copy; 2026 Placement Portal. All rights reserved.</p>
      </div>

    </div>
  </div>
</template>

<script>
export default {
  name: 'StudentRegistration',
  emits: ['registered', 'login-here'],

  data() {
    return {
      form: {
        fullName: '',
        phone: '',
        email: '',
        username: '',
        password: '',
        confirmPassword: '',
        agreeTerms: false,
      },
      isLoading: false,
      registerError: '',
      registerSuccess: '',
      showPassword: false,
      showConfirmPassword: false,
    }
  },

  methods: {
    validateForm() {
      this.registerError = ''

      if (this.form.fullName.trim().length < 3) {
        this.registerError = 'Full name must be at least 3 characters'
        return false
      }
      if (!/^[0-9+\-\s()]+$/.test(this.form.phone)) {
        this.registerError = 'Invalid phone number format'
        return false
      }
      if (!this.form.email.match(/^[^\s@]+@[^\s@]+\.[^\s@]+$/)) {
        this.registerError = 'Invalid email address'
        return false
      }
      if (this.form.username.trim().length < 3) {
        this.registerError = 'Username must be at least 3 characters'
        return false
      }
      if (this.form.password.length < 6) {
        this.registerError = 'Password must be at least 6 characters'
        return false
      }
      if (this.form.password !== this.form.confirmPassword) {
        this.registerError = 'Passwords do not match'
        return false
      }
      if (!this.form.agreeTerms) {
        this.registerError = 'You must agree to the Terms and Conditions'
        return false
      }

      return true
    },

    handleRegister() {
      if (!this.validateForm()) return

      this.isLoading = true

      // Simulated successful programmatic registration
      setTimeout(() => {
        this.isLoading = false
        this.registerSuccess = 'Registration successful! Syncing session...'
        
        localStorage.setItem('token', 'simulated_premium_jwt_token_auth')

        setTimeout(() => {
          this.$emit('registered')
        }, 1500)
      }, 2000)
    },
  },
}
</script>

<style scoped>
/* Unified Background System Gradient matching previous pages */
.bg-gradient-premium {
  background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
}

/* Glassmorphic White Container Base */
.register-card {
  border-radius: 24px !important;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(12px);
}

/* Brand Rounded Header Ring */
.logo-circle {
  width: 60px;
  height: 60px;
  background-color: #f0f4f8;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 16px;
}

/* Custom Floating Input Styling overrides */
.custom-input {
  border: 1.5px solid #e2e8f0 !important;
  border-radius: 12px !important;
  background-color: #f8fafc !important;
  transition: all 0.2s ease-in-out;
}
.custom-input:focus {
  background-color: #ffffff !important;
  border-color: #3b82f6 !important;
  box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.15) !important;
}

/* Standard Checkbox Accent Utility Override */
.custom-checkbox {
  accent-color: #3b82f6;
  width: 1.05rem;
  height: 1.05rem;
}

/* Premium Gradient Layout Callout Button */
.btn-register {
  transition: all 0.2s ease;
  background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
  border: none;
}
.btn-register:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 6px 15px rgba(29, 78, 216, 0.3) !important;
  filter: brightness(1.1);
}
.btn-register:active:not(:disabled) {
  transform: translateY(1px);
}

/* Structural Layout Assist Utilities */
.tracking-wide { letter-spacing: 0.5px; }
.pointer-cursor { cursor: pointer; }
.hover-underline:hover { text-decoration: underline !important; }
</style>