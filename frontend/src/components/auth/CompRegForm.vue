<template>
  <div class="container-fluid min-vh-100 d-flex align-items-center justify-content-center bg-gradient-premium py-5 px-3">
    <div class="w-100" style="max-width: 520px;">
      
      <div class="card border-0 shadow-lg register-card p-4 p-sm-5">
        
        <div class="text-center mb-4">
          <div class="register-icon-box mx-auto mb-3 shadow-sm">
            <i class="bi bi-building-fill text-success fs-2"></i>
          </div>
          <h2 class="fw-bold text-dark m-0 tracking-wide">Company Registration</h2>
          <p class="text-muted small mt-1">Create an employer account to find top talent</p>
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

        <form @submit.prevent="submitForm" class="row g-3">

          <div class="col-12 form-floating">
            <input 
              type="text" 
              class="form-control custom-input" 
              id="CompanyName" 
              placeholder="Company Name" 
              v-model="form.CompanyName" 
              required 
              @input="registerError = ''"
            /> 
            <label for="CompanyName" class="text-muted ms-2">
              <i class="bi bi-briefcase me-2"></i>Company Name
            </label>
          </div>

          <div class="col-12 form-floating">
            <input 
              type="url" 
              class="form-control custom-input" 
              id="website" 
              placeholder="Company Website" 
              v-model="form.website" 
              required 
              @input="registerError = ''"
            /> 
            <label for="website" class="text-muted ms-2">
              <i class="bi bi-globe me-2"></i>Company Website (e.g., https://example.com)
            </label>
          </div>

          <div class="col-12 form-floating">
            <input 
              type="tel" 
              class="form-control custom-input" 
              id="phone" 
              placeholder="HR Contact Number" 
              v-model="form.phone" 
              pattern="[0-9+\-\s()]+"
              required 
              @input="registerError = ''"
            />
            <label for="phone" class="text-muted ms-2">
              <i class="bi bi-telephone me-2"></i>HR Contact Number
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
              class="form-control custom-input pe-5" 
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
                I agree to the <a href="#" class="login-link fw-semibold text-decoration-none hover-underline">Terms and Conditions</a>
              </label>
            </div>
          </div>

          <div class="col-12 mt-4">
            <button 
              type="submit" 
              class="btn btn-success w-100 py-2.5 rounded-3 fw-semibold shadow text-uppercase tracking-wider btn-register d-flex align-items-center justify-content-center gap-2"
              :disabled="isLoading"
            >
              <template v-if="!isLoading">
                <i class="bi bi-check-circle-fill"></i> Register Company
              </template>
              <template v-else>
                <span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span>
                <span>Processing Workspace...</span>
              </template>
            </button>
          </div>

        </form>

        <div class="text-center border-top mt-4 pt-3">
          <p class="text-muted small mb-1">Already have an account?</p>
          <button type="button" @click="$emit('login-here')" class="btn btn-link login-link p-0 fw-semibold text-decoration-none hover-underline small">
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
  name: 'CompRegForm',
  emits: ['registered', 'login-here'],
  data() {
    return {
      form: {
        CompanyName: '',
        website: '',
        phone: '',
        email: '',
        username: '',
        password: '',
        agreeTerms: false
      },
      isLoading: false,
      registerError: '',
      registerSuccess: '',
      showPassword: false
    }
  },
  methods: {
    validateForm() {
      this.registerError = ''

      if (this.form.CompanyName.trim().length < 2) {
        this.registerError = 'Company name must be at least 2 characters'
        return false
      }
      if (!/^(https?:\/\/)?([\da-z.-]+)\.([a-z.]{2,6})([\/\w .-]*)*\/?$/.test(this.form.website)) {
        this.registerError = 'Please enter a valid website URL'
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
      if (!this.form.agreeTerms) {
        this.registerError = 'You must agree to the Terms and Conditions'
        return false
      }

      return true
    },

    submitForm() {
      if (!this.validateForm()) return

      this.isLoading = true

      // Simulated local registration timeout flow
      setTimeout(() => {
        this.isLoading = false
        this.registerSuccess = 'Registration successful! Directing to layout portal...'
        
        localStorage.setItem('token', 'simulated_premium_company_jwt_token_auth')

        setTimeout(() => {
          this.$emit('registered')
        }, 1500)
      }, 2000)
    }
  }
}
</script>

<style scoped>
/* Unified Premium Dark-Cyan Gradient background */
.bg-gradient-premium {
  background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
}

/* Glassmorphism Card Layout */
.register-card {
  border-radius: 24px !important;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(12px);
}

/* Icon Container in Header (Light green tone background) */
.register-icon-box {
  width: 60px;
  height: 60px;
  background-color: #f0fdf4;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 16px;
}

/* Modern Input Design */
.custom-input {
  border: 1.5px solid #e2e8f0 !important;
  border-radius: 12px !important;
  background-color: #f8fafc !important;
  transition: all 0.2s ease-in-out;
}

/* Focused field interactions: soft green glow to stay on-brand */
.custom-input:focus {
  background-color: #ffffff !important;
  border-color: #10b981 !important;
  box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.15) !important;
}

/* Standard Checkbox Accent Utility Override */
.custom-checkbox {
  accent-color: #10b981;
  width: 1.05rem;
  height: 1.05rem;
}

/* Premium Success Green Gradient Button Layout */
.btn-register {
  transition: all 0.2s ease;
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  border: none;
}
.btn-register:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 6px 15px rgba(5, 150, 105, 0.3) !important;
  filter: brightness(1.1);
}
.btn-register:active:not(:disabled) {
  transform: translateY(1px);
}

/* Styling for the login redirection link */
.login-link {
  color: #059669;
  transition: color 0.2s ease;
}
.login-link:hover {
  color: #047857;
  text-decoration: underline !important;
}

/* Structural Layout Assist Utilities */
.tracking-wide { letter-spacing: 0.5px; }
.pointer-cursor { cursor: pointer; }
.hover-underline:hover { text-decoration: underline !important; }
</style>