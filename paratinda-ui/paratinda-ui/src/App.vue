<template>
  <div class="window-wrapper">
    <div class="window-container">
      <aside class="sidebar">
        <div class="sidebar-content">
          <div class="logo-section">
              <div class="logo-box paratinda-logo">
                <img src="../src/components/icons/CSDC105.png" alt="ParaTinda Logo">
                </img></div>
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
              <span class="lock-icon">🛡️</span> SECURE ACCESS
            </div>
            <h2 class="form-title">Admin Login</h2>
            <p class="form-subtitle">Enter your credentials to manage your store environment.</p>
          </header>
          
          <form class="form-container" @submit.prevent="handleAuth">
            <div class="input-group">
              <label>ADMIN USERNAME</label>
              <input v-model="credentials.username" type="text" placeholder="Username" required>
            </div>

            <div class="input-group">
              <div class="label-row">
                <label>PASSWORD</label>
                <a href="#" class="forgot-link">FORGOT?</a>
              </div>
              <input v-model="credentials.password" type="password" placeholder="********" required>
            </div>

            <div v-if="feedback.message" :class="['feedback', feedback.type]">
              {{ feedback.message }}
            </div>

            <div class="action-stack">
              <button type="submit" class="btn-login">
                Login
              </button>
             <button type="button" class="btn-register" @click="$router.push('/register')">
            Register New Admin
           </button>
            </div>
          </form>

          <footer class="legal-notice">
            "Authorized access only. All system interactions are subject to audit and security logging. Please ensure you are using a secure network."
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

.sidebar-content {
  width: 100%;
}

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
}

.brand-text {
  text-align: center;
}

.brand-name { font-size: 28px; font-weight: 700; margin: 0; letter-spacing: -1px; line-height: 1; }
.brand-tagline { font-size: 9px; font-weight: 600; letter-spacing: 1px; opacity: 0.8; margin: 4px 0 0 0; }

.content-area { 
  flex: 1; 
  display: flex; 
  flex-direction: column; 
  justify-content: center; 
  align-items: center; 
  padding: 40px;
  overflow-y: auto;
}

.logo-placeholder { display: flex; flex-direction: column; align-items: center; text-align: center; margin-bottom: 40px; }
.paratinda-logo img { width: 200px; height: 100px; margin-bottom: 10px; }
.login-box { width: 100%; max-width: 420px; }

.secure-badge { font-size: 10px; font-weight: 800; color: #4a8a4a; letter-spacing: 2px; margin-bottom: 10px; }
.form-title { font-size: 32px; font-weight: 800; color: #1a1a1a; margin: 0; }
.form-subtitle { font-size: 14px; color: #666; margin-top: 10px; margin-bottom: 30px; }

.form-container { display: flex; flex-direction: column; gap: 20px; }
.input-group { display: flex; flex-direction: column; gap: 8px; }
.input-group label { font-size: 10px; font-weight: 800; color: #888; }

.label-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.forgot-link {
  font-size: 10px;
  color: #d4a373;
  text-decoration: none;
  font-weight: 700;
}

.input-group input {
  background: #fcfdfc; border: 1px solid #e0e6e0; padding: 14px; 
  border-radius: 8px; font-size: 14px; outline: none;
}

.action-stack {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-top: 10px;
}

.btn-login {
  background-color: #3b733b; color: white; border: none; padding: 16px;
  font-size: 14px; font-weight: 700; border-radius: 8px; cursor: pointer;
  transition: background 0.2s;
}

.btn-login:hover {
  background-color: #2d5a2d;
}

.btn-register {
  background-color: transparent;
  color: #4a8a4a;
  border: 1px solid #4a8a4a;
  padding: 14px;
  font-size: 13px;
  font-weight: 700;
  border-radius: 8px;
  cursor: pointer;
  transition: 0.2s;
}

.btn-register:hover {
  background-color: rgba(74, 138, 74, 0.05);
}

.legal-notice {
  margin-top: 40px; font-size: 11px; color: #999; text-align: center;
  border-top: 1px solid #e0e0e0; padding-top: 20px; font-style: italic;
}

.feedback { padding: 10px; border-radius: 6px; font-size: 12px; text-align: center; margin-top: 10px; }
.success { background: #d4edda; color: #155724; }
.error { background: #f8d7da; color: #721c24; }

@media (max-width: 850px) {
  .window-container {
    flex-direction: column; 
  }

  .sidebar {
    width: 100%;
    height: auto;
    padding: 15px 25px;
    justify-content: flex-start;
    align-items: flex-start;
  }

  .sidebar-content {
    width: auto;
  }

  .logo-section {
    flex-direction: row;
    align-items: center;
    justify-content: flex-start;
    gap: 15px;
  }

  .logo-box {
    width: 50px;
    height: 40px;
    margin-bottom: 0;
  }

  .brand-text {
    text-align: left; 
  }

  .brand-name {
    font-size: 20px;
  }

  .brand-tagline {
    font-size: 8px;
    margin: 2px 0 0 0;
  }

  .content-area {
    padding: 30px 20px;
    justify-content: center;
  }
}
</style>