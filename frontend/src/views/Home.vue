<template>
  <div class="placement-container">
    <div class="placement-background"></div>

    <div class="placement-content">
      <section class="hero-section">
        <div class="hero-content">
          <div class="icon-wrapper animate-bounce">
            <i class="bi bi-briefcase-fill"></i>
          </div>

          <h1 class="hero-title">
            Placement Portal
          </h1>

          <p class="hero-subtitle">
            Connecting Students, Companies and Administrators
          </p>

          <div class="hero-divider"></div>
        </div>
      </section>

      <section class="cards-section">
        <div class="cards-grid">
          
          <div class="portal-card admin-card">
            <div class="card-inner">
              <div class="icon-box admin-icon">
                <i class="bi bi-shield-lock-fill"></i>
              </div>

              <h3 class="card-title">Admin</h3>

              <p class="card-description">
                Manage students, companies, job postings and portal operations with full control.
              </p>

              <button
                class="portal-button admin-button"
                @click="$router.push('/admin')"
              >
                <span>Enter Portal</span>
                <i class="bi bi-arrow-right-short"></i>
              </button>
            </div>
          </div>

          <div class="portal-card student-card">
            <div class="card-inner">
              <div class="icon-box student-icon">
                <i class="bi bi-mortarboard-fill"></i>
              </div>

              <h3 class="card-title">Student</h3>

              <p class="card-description">
                Apply for jobs, track your applications and build your professional profile.
              </p>

              <button
                class="portal-button student-button"
                @click="$router.push('/student')"
              >
                <span>Enter Portal</span>
                <i class="bi bi-arrow-right-short"></i>
              </button>
            </div>
          </div>

          <div class="portal-card company-card">
            <div class="card-inner">
              <div class="icon-box company-icon">
                <i class="bi bi-building-fill"></i>
              </div>

              <h3 class="card-title">Company</h3>

              <p class="card-description">
                Post opportunities, review candidates and manage recruitment easily.
              </p>

              <button
                class="portal-button company-button"
                @click="$router.push('/company')"
              >
                <span>Enter Portal</span>
                <i class="bi bi-arrow-right-short"></i>
              </button>
            </div>
          </div>

        </div>
      </section>
    </div>
  </div>
</template>

<script>
export default {
  name: 'PlacementPortal',
  data() {
    return {}
  }
}
</script>

<style scoped>
/* ===== Base Reset ===== */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

/* ===== Main Container (Screen Scroll Lock) ===== */
.placement-container {
  height: 100vh;
  width: 100vw;
  position: fixed;   /* Isse ye screen boundaries ke saath chipak jayega */
  top: 0;
  left: 0;
  overflow: hidden;  /* Kisi bhi tarah ka left-right ya upar-niche scroll pure page par block */
  z-index: 1;
}
/* ===== Fixed Full-Screen Background ===== */
.placement-background {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  z-index: 0;
}

/* ===== Clean Content Scroll Layer ===== */
.placement-content {
  position: relative;
  z-index: 1;
  height: 100vh;
  width: 100vw;
  overflow-y: auto;  /* Agar mobile par cards niche tak jayein toh sirf vertical scroll hoga */
  overflow-x: hidden !important; /* Left-right move karne waala scroll wheel permanent khatam */
  padding: 3rem 1rem;
  display: flex;
  flex-direction: column;
}

/* Hero Section */
.hero-section {
  text-align: center;
  color: white;
  margin-bottom: 2rem;
  padding: 1rem 0;
  animation: slideDown 0.8s ease-out;
  flex-shrink: 0;
}

.hero-content {
  max-width: 600px;
  margin: 0 auto;
}

.icon-wrapper {
  display: inline-block;
  font-size: 3.5rem;
  margin-bottom: 1.5rem;
  animation: float 3s ease-in-out infinite;
}

.hero-title {
  font-size: clamp(2rem, 8vw, 3.5rem);
  font-weight: 700;
  margin-bottom: 1rem;
  letter-spacing: -0.5px;
}

.hero-subtitle {
  font-size: clamp(0.95rem, 3vw, 1.25rem);
  color: rgba(255, 255, 255, 0.8);
  margin-bottom: 2rem;
  font-weight: 500;
}

.hero-divider {
  width: 60px;
  height: 3px;
  background: rgba(255, 255, 255, 0.6);
  margin: 0 auto;
}

/* Cards Section */
.cards-section {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
}

.cards-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 1rem;
}

/* Portal Cards */
.portal-card {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.3);
  backdrop-filter: blur(10px);
  height: 100%;
  display: flex;
  flex-direction: column;
}

.portal-card:hover {
  transform: translateY(-12px) scale(1.02);
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.25);
}

.card-inner {
  padding: 2.5rem 2rem;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  flex-grow: 1;
}

.icon-box {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2.2rem;
  color: white;
  margin-bottom: 1.5rem;
  transition: all 0.3s ease;
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
}

.admin-icon {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.student-icon {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.company-icon {
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
}

.portal-card:hover .icon-box {
  transform: scale(1.1) rotate(5deg);
}

.card-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #222;
  margin-bottom: 1rem;
  letter-spacing: -0.3px;
}

.card-description {
  font-size: 0.95rem;
  color: #666;
  line-height: 1.6;
  margin-bottom: 1.5rem;
  flex-grow: 1;
}

/* Buttons */
.portal-button {
  width: 100%;
  padding: 0.85rem 1.5rem;
  font-size: 1rem;
  font-weight: 600;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  color: white;
  margin-top: auto;
}

.admin-button {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.student-button {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.company-button {
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
}

.portal-button:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
}

.portal-button i {
  font-size: 1.1rem;
  transition: transform 0.3s ease;
}

.portal-button:hover i {
  transform: translateX(3px);
}

/* Animations */
@keyframes slideDown {
  from { opacity: 0; transform: translateY(-30px); }
  to { opacity: 1; transform: translateY(0); }
}

@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-15px); }
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-10px); }
}

.animate-bounce {
  animation: bounce 2s infinite;
}

/* ===== Responsive Media Queries ===== */
@media (max-width: 992px) {
  .placement-content { padding: 2rem 1rem; }
  .cards-grid { grid-template-columns: repeat(2, 1fr); }
}

@media (max-width: 768px) {
  .cards-grid { grid-template-columns: 1fr; max-width: 450px; }
  .hero-section { margin-bottom: 1rem; }
}
</style>