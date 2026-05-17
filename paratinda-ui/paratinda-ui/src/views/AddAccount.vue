<template>
  <div class="login-wrapper">
    <!-- Background decoration -->
    <div class="bg-blob blob-1"></div>
    <div class="bg-blob blob-2"></div>

    <div class="login-card">
      <!-- Logo + Brand -->
      <div class="brand-section">
        <div class="logo-box">
          <img src="/src/components/icons/CSDC105.png" alt="ParaTinda Logo" />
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
          <span>🛡️</span> ADMIN REGISTRATION
        </div>
        <h2 class="form-title">Create Account</h2>
        <p class="form-subtitle">Register a new administrator for the store management system.</p>
      </div>

      <!-- Form -->
      <form class="form-container" @submit.prevent="handleRegister">

        <div class="input-group">
          <label>FULL NAME</label>
          <input v-model="form.fullname" type="text" placeholder="e.g. Juan dela Cruz" required />
        </div>

        <div class="input-group">
          <label>ADMIN USERNAME</label>
          <input v-model="form.username" type="text" placeholder="Choose a username" required />
        </div>

        <div class="row-group">
          <div class="input-group">
            <label>PASSWORD</label>
            <input v-model="form.password" type="password" placeholder="••••••••" required />
          </div>
          <div class="input-group">
            <label>CONFIRM PASSWORD</label>
            <input v-model="form.confirmPassword" type="password" placeholder="••••••••" required />
          </div>
        </div>

        <!-- <div class="input-group">
          <label>ROLE</label>
          <select v-model="form.role">
            <option value="admin">Admin</option>
            <option value="superadmin">Super Admin</option>
            <option value="staff">Staff</option>
          </select>
        </div> -->

        <div v-if="feedback.message" :class="['feedback', feedback.type]">
          {{ feedback.message }}
        </div>

        <div class="action-stack">
          <button type="submit" class="btn-login" :disabled="loading">
            {{ loading ? 'Creating Account...' : 'Create Admin Account' }}
          </button>
          <button type="button" class="btn-register" @click="$router.push('/')">
            ← Back to Login
          </button>
        </div>

      </form>

      <footer class="legal-notice">
        New admin accounts are subject to audit logging. Ensure this registration is authorized before proceeding.
      </footer>
    </div>
  </div>
</template>

<script>
import { api } from '../api'

export default {
  data() {
    return {
      form: {
        fullname: '',
        username: '',
        password: '',
        confirmPassword: '',
        role: 'admin'
      },
      feedback: { message: '', type: '' },
      loading: false
    }
  },
  methods: {
    async handleRegister() {
      this.feedback = { message: '', type: '' }

      if (!this.form.fullname || !this.form.username || !this.form.password || !this.form.confirmPassword) {
        return this.setFeedback('Please fill in all fields.', 'error')
      }

      if (this.form.password !== this.form.confirmPassword) {
        return this.setFeedback('Passwords do not match.', 'error')
      }

      if (this.form.password.length < 6) {
        return this.setFeedback('Password must be at least 6 characters.', 'error')
      }

      this.loading = true

      try {
        const payload = {
          fullname: this.form.fullname,
          username: this.form.username,
          password: this.form.password,
          role: this.form.role
        }

        const response = await api.post('/api/auth/register', payload)
        this.setFeedback(response.data.message || 'Account created successfully!', 'success')
        this.form = { fullname: '', username: '', password: '', confirmPassword: '', role: 'admin' }
        setTimeout(() => this.$router.push('/'), 1500)

      } catch (error) {
        const msg = error.response?.data?.message || 'Failed to create account. Check server connection.'
        this.setFeedback(msg, 'error')
      } finally {
        this.loading = false
      }
    },

    setFeedback(msg, type) {
      this.feedback = { message: msg, type }
    }
  }
}
</script>

<style scoped>
/* ── Variables ── */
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
  overflow-y: auto;
  padding: 24px;
  box-sizing: border-box;
}

/* ── Decorative background blobs ── */
.bg-blob {
  position: fixed;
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

/* ── Card ── */
.login-card {
  position: relative;
  z-index: 1;
  background: var(--surface);
  border-radius: 28px;
  padding: 40px 44px 36px;
  width: 100%;
  max-width: 480px;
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

/* ── Brand ── */
.brand-section {
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
}
.logo-box {
  width: 64px;
  height: 64px;
  flex-shrink: 0;
  background: linear-gradient(135deg, #e6fdf9, #ccf7f0);
  border-radius: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  border: 1px solid rgba(20, 184, 166, 0.2);
  box-shadow: 0 8px 20px rgba(15, 118, 110, 0.12);
}

.logo-box img {
  width: 48px;
  height: 48px;
  object-fit: contain;
}

.brand-text {
  text-align: left;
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

/* ── Form Header ── */
.form-header { margin-bottom: 24px; }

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
  gap: 16px;
}

.row-group {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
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

.input-group input,
.input-group select {
  padding: 13px 16px;
  border: 1px solid var(--border);
  border-radius: 14px;
  font-size: 14px;
  font-family: inherit;
  background: var(--surface-soft);
  color: var(--text-primary);
  outline: none;
  transition: border-color 0.25s, box-shadow 0.25s, background 0.25s;
  box-sizing: border-box;
  width: 100%;
}

.input-group input:focus,
.input-group select:focus {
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
  font-family: inherit;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
  box-shadow: 0 8px 20px rgba(15, 118, 110, 0.2);
}

.btn-login:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 14px 30px rgba(15, 118, 110, 0.28);
}

.btn-login:disabled {
  opacity: 0.65;
  cursor: not-allowed;
  transform: none;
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
  font-family: inherit;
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
@media (max-width: 520px) {
  .login-card {
    padding: 32px 24px 28px;
    border-radius: 20px;
  }

  .row-group {
    grid-template-columns: 1fr;
    gap: 16px;
  }

  .brand-name { font-size: 24px; }
  .form-title { font-size: 20px; }
}
</style>