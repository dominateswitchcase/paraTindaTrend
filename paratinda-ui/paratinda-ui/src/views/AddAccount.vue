<template>
  <div class="window-wrapper">
    <div class="window-container">
      <aside class="sidebar">
        <div class="sidebar-content">
          <div class="logo-section">
            <div class="logo-box paratinda-logo">
              <img src="../src/components/icons/CSDC105.png" alt="ParaTinda Logo">
            </div>
            <div class="brand-text">
              <h1 class="brand-name">ParaTinda</h1>
              <p class="brand-tagline">STORE MANAGEMENT SYSTEM</p>
            </div>
          </div>
        </div>
      </aside>

      <main class="content-area">
        <div class="login-box">
          <header class="form-header">
            <div class="secure-badge">
              <span class="lock-icon">🛡️</span> ADMIN REGISTRATION
            </div>
            <h2 class="form-title">Create Account</h2>
            <p class="form-subtitle">Register a new administrator for the store management system.</p>
          </header>

          <form class="form-container" @submit.prevent="handleRegister">

            <div class="input-group">
              <label>FULL NAME</label>
              <input
                v-model="form.fullname"
                type="text"
                placeholder="e.g. Juan dela Cruz"
                required
              >
            </div>

            <div class="input-group">
              <label>ADMIN USERNAME</label>
              <input
                v-model="form.username"
                type="text"
                placeholder="Choose a username"
                required
              >
            </div>

            <div class="row-group">
              <div class="input-group">
                <label>PASSWORD</label>
                <input
                  v-model="form.password"
                  type="password"
                  placeholder="********"
                  required
                >
              </div>
              <div class="input-group">
                <label>CONFIRM PASSWORD</label>
                <input
                  v-model="form.confirmPassword"
                  type="password"
                  placeholder="********"
                  required
                >
              </div>
            </div>

            <div class="input-group">
              <label>ROLE</label>
              <select v-model="form.role">
                <option value="admin">Admin</option>
                <option value="superadmin">Super Admin</option>
                <option value="staff">Staff</option>
              </select>
            </div>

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
            "New admin accounts are subject to audit logging. Ensure this registration is authorized before proceeding."
          </footer>
        </div>
      </main>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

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

      // Client-side validation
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

        const response = await axios.post('http://localhost:5000/api/auth/register', payload)

        this.setFeedback(response.data.message || 'Account created successfully!', 'success')

        // Reset form
        this.form = { fullname: '', username: '', password: '', confirmPassword: '', role: 'admin' }

        // Redirect back to login after short delay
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
.window-wrapper {
  font-family: 'Inter', 'Segoe UI', sans-serif;
  position: fixed;
  top: 0; left: 0;
  width: 100vw; height: 100vh;
  background-color: #f1f4f1;
  display: flex;
}

.window-container {
  display: flex;
  width: 100%;
  height: 100%;
  flex-direction: row;
}

/* ── Sidebar ── */
.sidebar {
  width: 320px;
  background-color: #4a8a4a;
  color: white;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 40px;
  flex-shrink: 0;
  transition: all 0.4s ease;
}

.sidebar-content { width: 100%; }

.logo-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.logo-box {
  width: 80px; height: 60px;
  background: rgba(255,255,255,0.2);
  border-radius: 4px;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.logo-box img { width: 100%; height: 100%; object-fit: cover; }

.brand-text { text-align: center; }
.brand-name { font-size: 28px; font-weight: 700; margin: 0; letter-spacing: -1px; line-height: 1; }
.brand-tagline { font-size: 9px; font-weight: 600; letter-spacing: 1px; opacity: 0.8; margin: 4px 0 0 0; }

/* ── Content ── */
.content-area {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  padding: 40px;
  overflow-y: auto;
}

.login-box { width: 100%; max-width: 480px; }

/* ── Form Header ── */
.secure-badge { font-size: 10px; font-weight: 800; color: #4a8a4a; letter-spacing: 2px; margin-bottom: 10px; }
.form-title { font-size: 32px; font-weight: 800; color: #1a1a1a; margin: 0; }
.form-subtitle { font-size: 14px; color: #666; margin-top: 10px; margin-bottom: 30px; }

/* ── Form Fields ── */
.form-container { display: flex; flex-direction: column; gap: 20px; }

.row-group { display: flex; gap: 14px; }
.row-group .input-group { flex: 1; }

.input-group { display: flex; flex-direction: column; gap: 8px; }
.input-group label { font-size: 10px; font-weight: 800; color: #888; letter-spacing: 0.05em; }

.input-group input,
.input-group select {
  background: #fcfdfc;
  border: 1px solid #e0e6e0;
  padding: 14px;
  border-radius: 8px;
  font-size: 14px;
  font-family: inherit;
  outline: none;
  transition: border-color 0.2s;
}

.input-group input:focus,
.input-group select:focus { border-color: #4a8a4a; }

/* ── Buttons ── */
.action-stack { display: flex; flex-direction: column; gap: 12px; margin-top: 10px; }

.btn-login {
  background-color: #3b733b; color: white; border: none; padding: 16px;
  font-size: 14px; font-weight: 700; border-radius: 8px; cursor: pointer;
  font-family: inherit; transition: background 0.2s;
}
.btn-login:hover:not(:disabled) { background-color: #2d5a2d; }
.btn-login:disabled { opacity: 0.65; cursor: not-allowed; }

.btn-register {
  background-color: transparent; color: #4a8a4a;
  border: 1px solid #4a8a4a; padding: 14px;
  font-size: 13px; font-weight: 700; border-radius: 8px;
  cursor: pointer; font-family: inherit; transition: 0.2s;
}
.btn-register:hover { background-color: rgba(74, 138, 74, 0.05); }

/* ── Feedback ── */
.feedback { padding: 10px; border-radius: 6px; font-size: 12px; text-align: center; }
.success { background: #d4edda; color: #155724; }
.error { background: #f8d7da; color: #721c24; }

/* ── Footer ── */
.legal-notice {
  margin-top: 40px; font-size: 11px; color: #999; text-align: center;
  border-top: 1px solid #e0e0e0; padding-top: 20px; font-style: italic;
}

/* ── Responsive ── */
@media (max-width: 850px) {
  .window-container { flex-direction: column; }

  .sidebar {
    width: 100%; height: auto;
    padding: 15px 25px;
    justify-content: flex-start;
    align-items: flex-start;
  }

  .sidebar-content { width: auto; }

  .logo-section {
    flex-direction: row;
    align-items: center;
    justify-content: flex-start;
    gap: 15px;
  }

  .logo-box { width: 50px; height: 40px; }
  .brand-text { text-align: left; }
  .brand-name { font-size: 20px; }
  .brand-tagline { font-size: 8px; margin: 2px 0 0 0; }

  .content-area { padding: 30px 20px; justify-content: flex-start; }

  .row-group { flex-direction: column; gap: 20px; }
}
</style>