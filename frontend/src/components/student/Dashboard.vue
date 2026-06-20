<template>
  <div class="min-vh-100 bg-light-subtle d-flex flex-column">
    
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark shadow-sm px-4 py-3">
      <div class="container-fluid">
        <span class="navbar-brand fw-bold d-flex align-items-center tracking-wide">
          <i class="bi bi-mortarboard-fill text-primary fs-4 me-2"></i>
          STUDENT PORTAL
        </span>
        
        <div class="ms-auto">
          <button
            class="btn btn-outline-danger btn-sm px-3 py-2 rounded-3 fw-semibold transition-all d-flex align-items-center"
            @click="logout">
            <i class="bi bi-box-arrow-right me-2"></i>Logout
          </button>
        </div>
      </div>
    </nav>

    <div class="container my-5 flex-grow-1">
      <div class="row">
        <div class="col-12">
          
          <div class="card border-0 shadow-sm bg-gradient-welcome text-white p-4 p-md-5 mb-4 position-relative overflow-hidden rounded-4">
            <div class="position-relative z-1">
              <span class="badge bg-primary-subtle text-primary px-3 py-2 rounded-pill fw-bold mb-3 text-uppercase tracking-wider">
                Active Session
              </span>
              <h1 class="fw-bold display-6 mb-2">Welcome Back, Student!</h1>
              <p class="text-white-50 max-w-xl mb-0">
                Access your academic schedules, grades, documents, and connect directly with company opportunities all from your unified workspace dashboard.
              </p>
            </div>
            <div class="decorative-circle"></div>
          </div>

          <div class="row g-4">
            <div class="col-12 col-md-6 col-lg-4">
              <div class="card border-0 shadow-sm h-100 rounded-4 p-4 dashboard-action-card">
                <div class="d-flex align-items-center mb-3">
                  <div class="feature-icon bg-primary-subtle text-primary rounded-3 me-3">
                    <i class="bi bi-book-half fs-4"></i>
                  </div>
                  <h5 class="fw-bold m-0 text-dark">My Courses</h5>
                </div>
                <p class="text-muted small">View your active curriculum, lecture resources, and attendance data.</p>
              </div>
            </div>

            <div class="col-12 col-md-6 col-lg-4">
              <div class="card border-0 shadow-sm h-100 rounded-4 p-4 dashboard-action-card">
                <div class="d-flex align-items-center mb-3">
                  <div class="feature-icon bg-success-subtle text-success rounded-3 me-3">
                    <i class="bi bi-briefcase-fill fs-4"></i>
                  </div>
                  <h5 class="fw-bold m-0 text-dark">Job Openings</h5>
                </div>
                <p class="text-muted small">Browse through registered company profiles and apply for active recruitment drives.</p>
              </div>
            </div>

            <div class="col-12 col-md-6 col-lg-4">
              <div class="card border-0 shadow-sm h-100 rounded-4 p-4 dashboard-action-card">
                <div class="d-flex align-items-center mb-3">
                  <div class="feature-icon bg-warning-subtle text-warning rounded-3 me-3">
                    <i class="bi bi-gear-wide-connected fs-4"></i>
                  </div>
                  <h5 class="fw-bold m-0 text-dark">Account Settings</h5>
                </div>
                <p class="text-muted small">Update your academic portfolio, phone contact information, and security password settings.</p>
              </div>
            </div>
          </div>

        </div>
      </div>
    </div>

  </div>
</template>

<script>
export default {
  name: "StudentDashboard",
  methods: {
    logout() {
      localStorage.removeItem("token");
      // Optional: If you use Vue Router, use this.$router.push('/login') instead of reload
      location.reload();
    }
  }
};
</script>

<style scoped>
/* Gradient for the Welcome Area */
.bg-gradient-welcome {
  background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
}

/* Rounded Corner Utility fixes */
.rounded-4 {
  border-radius: 1rem !important;
}

/* Micro-transitions for utility updates */
.transition-all {
  transition: all 0.2s ease-in-out;
}

/* Letter tracking */
.tracking-wide {
  letter-spacing: 0.5px;
}

/* Abstract design background circle inside greeting block */
.decorative-circle {
  position: absolute;
  width: 300px;
  height: 300px;
  background: radial-gradient(circle, rgba(59, 130, 246, 0.15) 0%, rgba(0,0,0,0) 70%);
  bottom: -100px;
  right: -50px;
  border-radius: 50%;
}

/* Feature Icon circle boxes */
.feature-icon {
  width: 48px;
  height: 48px;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* Interactive dashboard body grid blocks */
.dashboard-action-card {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
  cursor: pointer;
  background: #ffffff;
}
.dashboard-action-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 0.5rem 1.5rem rgba(0, 0, 0, 0.075) !important;
}

/* Profile Max Width utility rule */
.max-w-xl {
  max-width: 36rem;
}
</style>