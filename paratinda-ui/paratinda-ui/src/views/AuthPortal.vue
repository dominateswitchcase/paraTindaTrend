<template>
  <div class="login-wrapper">
    <!-- Background decoration -->
    <div class="bg-blob blob-1"></div>
    <div class="bg-blob blob-2"></div>

    <div class="login-card">
      <!-- Logo + Brand -->
      <div class="brand-section">
        <div class="logo-box">
          <img src="../src/components/icons/CSDC105.png" alt="ParaTinda Logo" />
        </div>
        <div class="brand-text">
          <h1 class="brand-name">ParaTinda</h1>
          <p class="brand-tagline">STORE MANAGEMENT SYSTEM</p>
        </div>
      </div>

      <div class="divider"></div>

      <!-- Form Header -->
      <div class="form-header">
        <div class="secure-badge">
          <span>🛡️</span> SECURE ACCESS
        </div>
        <h2 class="form-title">Admin Login</h2>
        <p class="form-subtitle">Enter your credentials to manage your store environment.</p>
      </div>

      <!-- Form -->
      <form class="form-container" @submit.prevent="handleAuth">
        <div class="input-group">
          <label>ADMIN USERNAME</label>
          <input v-model="credentials.username" type="text" placeholder="Username" required />
        </div>

        <div class="input-group">
          <div class="label-row">
            <label>PASSWORD</label>
            <a href="#" class="forgot-link">FORGOT?</a>
          </div>
          <input v-model="credentials.password" type="password" placeholder="••••••••" required />
        </div>

        <div v-if="feedback.message" :class="['feedback', feedback.type]">
          {{ feedback.message }}
        </div>

        <div class="action-stack">
          <button type="submit" class="btn-login">Login</button>
          <button type="button" class="btn-register" @click="$router.push('/register')">
            Register New Admin
          </button>
        </div>
      </form>

      <footer class="legal-notice">
        Authorized access only. All system interactions are subject to audit and security logging.
      </footer>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      credentials: { username: '', password: '' },
      feedback: { message: '', type: '' }
    }
  },
  methods: {
    async handleAuth() {
      try {
        const response = await axios.post(`http://localhost:5000/api/auth/login`, this.credentials)
        this.feedback = { message: response.data.message, type: 'success' }
        setTimeout(() => this.$router.push('/dashboard'), 1000)
      } catch (error) {
        this.feedback = { message: "Invalid credentials or connection error.", type: 'error' }
      }
    }
  }
}
</script>

<style scoped>
/* ── Variables (mirrors app design system) ── */
:root {
  --primary: #0f766e;
  --primary-light: #14b8a6;
  --success: #10b981;
  --danger: #ef4444;
  --surface: #ffffff;
  --surface-soft: #f0fdfb;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --border: #e2e8f0;
}

/* ── Full-page wrapper ── */
.login-wrapper {
  font-family: 'Segoe UI', sans-serif;
  position: fixed;
  inset: 0;
  background: linear-gradient(135deg, #f0fdfb 0%, #e6f7f5 50%, #f8fafc 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

/* ── Decorative background blobs ── */
.bg-blob {
  position: absolute;
  border-radius: 50%;
  filter: blur(80px);
  opacity: 0.18;
  pointer-events: none;
}

.blob-1 {
  width: 500px;
  height: 500px;
  background: radial-gradient(circle, #14b8a6, #0f766e);
  top: -120px;
  left: -120px;
}

.blob-2 {
  width: 400px;
  height: 400px;
  background: radial-gradient(circle, #10b981, #0f766e);
  bottom: -100px;
  right: -100px;
}

/* ── Login card ── */
.login-card {
  position: relative;
  z-index: 1;
  background: var(--surface);
  border-radius: 28px;
  padding: 40px 44px 36px;
  width: 100%;
  max-width: 440px;
  box-shadow:
    0 4px 6px rgba(15, 118, 110, 0.04),
    0 20px 60px rgba(15, 118, 110, 0.12),
    0 0 0 1px rgba(20, 184, 166, 0.1);
  animation: slideUp 0.45s cubic-bezier(0.22, 1, 0.36, 1) both;
}

@keyframes slideUp {
  from { opacity: 0; transform: translateY(24px); }
  to   { opacity: 1; transform: translateY(0); }
}

/* ── Brand section ── */
.brand-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 14px;
  margin-bottom: 24px;
}

.logo-box {
  width: 88px;
  height: 88px;
  background: linear-gradient(135deg, #e6fdf9, #ccf7f0);
  border-radius: 22px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  border: 1px solid rgba(20, 184, 166, 0.2);
  box-shadow: 0 8px 20px rgba(15, 118, 110, 0.12);
}

.logo-box img {
  width: 68px;
  height: 68px;
  object-fit: contain;
}

.brand-text {
  text-align: center;
}

.brand-name {
  margin: 0;
  font-size: 28px;
  font-weight: 800;
  color: var(--text-primary);
  letter-spacing: -0.5px;
  line-height: 1;
}

.brand-tagline {
  margin: 6px 0 0 0;
  font-size: 9px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--primary);
  text-transform: uppercase;
}

/* ── Divider ── */
.divider {
  height: 1px;
  background: linear-gradient(to right, transparent, var(--border), transparent);
  margin-bottom: 24px;
}

/* ── Form header ── */
.form-header {
  margin-bottom: 24px;
}

.secure-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 2px;
  color: var(--primary);
  background: #e6fdf9;
  border: 1px solid rgba(20, 184, 166, 0.25);
  padding: 5px 10px;
  border-radius: 20px;
  margin-bottom: 12px;
}

.form-title {
  margin: 0 0 6px 0;
  font-size: 22px;
  font-weight: 800;
  color: var(--text-primary);
}

.form-subtitle {
  margin: 0;
  font-size: 13px;
  color: var(--text-secondary);
  line-height: 1.5;
}

/* ── Form ── */
.form-container {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.input-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.input-group label {
  font-size: 11px;
  font-weight: 700;
  color: var(--text-primary);
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.label-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.forgot-link {
  font-size: 10px;
  font-weight: 700;
  color: var(--primary-light);
  text-decoration: none;
  letter-spacing: 0.05em;
  transition: color 0.2s;
}

.forgot-link:hover {
  color: var(--primary);
}

.input-group input {
  padding: 13px 16px;
  border: 1px solid var(--border);
  border-radius: 14px;
  font-size: 14px;
  background: var(--surface-soft);
  color: var(--text-primary);
  outline: none;
  transition: border-color 0.25s, box-shadow 0.25s, background 0.25s;
}

.input-group input:focus {
  border-color: var(--primary-light);
  box-shadow: 0 0 0 4px rgba(20, 184, 166, 0.12);
  background: var(--surface);
}

.input-group input::placeholder {
  color: #b0bec5;
}

/* ── Feedback ── */
.feedback {
  padding: 12px 16px;
  border-radius: 12px;
  font-size: 13px;
  font-weight: 500;
  border-left: 4px solid;
}

.feedback.success {
  background: #f0fdf4;
  color: #166534;
  border-left-color: var(--success);
}

.feedback.error {
  background: #fef2f2;
  color: #991b1b;
  border-left-color: var(--danger);
}

/* ── Buttons ── */
.action-stack {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-top: 4px;
}

.btn-login {
  width: 100%;
  padding: 15px;
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
  color: white;
  border: none;
  border-radius: 14px;
  font-size: 15px;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
  box-shadow: 0 8px 20px rgba(15, 118, 110, 0.2);
}

.btn-login:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(15, 118, 110, 0.28);
}

.btn-login:active {
  transform: translateY(0);
}

.btn-register {
  width: 100%;
  padding: 13px;
  background: transparent;
  color: var(--primary);
  border: 1.5px solid rgba(15, 118, 110, 0.3);
  border-radius: 14px;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  transition: background 0.25s, border-color 0.25s, transform 0.25s;
}

.btn-register:hover {
  background: rgba(15, 118, 110, 0.05);
  border-color: var(--primary);
  transform: translateY(-1px);
}

/* ── Footer ── */
.legal-notice {
  margin-top: 28px;
  font-size: 11px;
  color: #94a3b8;
  text-align: center;
  border-top: 1px solid var(--border);
  padding-top: 20px;
  font-style: italic;
  line-height: 1.6;
}

/* ── Responsive ── */
@media (max-width: 500px) {
  .login-card {
    padding: 32px 24px 28px;
    border-radius: 20px;
    margin: 16px;
  }

  .brand-name {
    font-size: 24px;
  }

  .form-title {
    font-size: 20px;
  }
}
</style>