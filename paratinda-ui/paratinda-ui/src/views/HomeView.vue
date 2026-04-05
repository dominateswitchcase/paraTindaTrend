<template>
  <div class="login-box">
    <div class="login-header">
      <h2>Admin Login</h2>
    </div>

    <form @submit.prevent="handleAuth" class="login-form">
      <div class="input-group">
        <label>ADMIN USERNAME</label>
        <div class="input-with-icon">
          <span class="icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg>
          </span>
          <input v-model="credentials.username" type="text" placeholder="Enter your username" required />
        </div>
      </div>

      <div class="input-group">
        <div class="label-row">
          <label>PASSWORD</label>
        </div>
        <div class="input-with-icon">
          <span class="icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
          </span>
          
          <input v-model="credentials.password" :type="showPassword ? 'text' : 'password'" placeholder="Enter your password" required />
          
          <button type="button" class="icon-right toggle-btn" @click="showPassword = !showPassword" aria-label="Toggle password visibility">
            <svg v-if="!showPassword" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path><circle cx="12" cy="12" r="3"></circle></svg>
            <svg v-else width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"></path><line x1="1" y1="1" x2="23" y2="23"></line></svg>
          </button>
        </div>
      </div>

      <div v-if="feedback.message" :class="['feedback', feedback.type]">
        {{ feedback.message }}
      </div>

      <div class="button-group">
        <button type="button" class="btn-login" @click="submit(true)" :disabled="loading">
          {{ loading && isLogin ? 'Logging in...' : 'Login' }}
        </button>
        
        <button type="button" class="btn-register" @click="submit(false)" :disabled="loading">
          {{ loading && !isLogin ? 'Registering...' : 'Register New Admin' }}
        </button>
      </div>

      <button type="button" class="btn-logout" @click="logout">Logout</button>
    </form>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'AdminLogin',
  data() {
    return {
      isLogin: true,
      loading: false,
      showPassword: false, 
      credentials: { username: '', password: '' },
      feedback: { message: '', type: '' }
    };
  },
  methods: {
    async submit(mode) {
      this.isLogin = mode;
      await this.handleAuth();
    },
    async handleAuth() {
      this.feedback.message = '';
      if (!this.credentials.username || !this.credentials.password) {
        return this.setFeedback('All fields are required.', 'error');
      }
      this.loading = true;
      const endpoint = this.isLogin ? '/api/auth/login' : '/api/auth/register';
      try {
        const response = await axios.post(`http://localhost:5000${endpoint}`, this.credentials);
        this.setFeedback(response.data.message, 'success');
        this.credentials.username = '';
        this.credentials.password = '';
        if (this.isLogin) {
          setTimeout(() => { if (this.$router) this.$router.push('/dashboard'); }, 1000);
        }
      } catch (error) {
        const msg = error.response && error.response.data ? error.response.data.message : 'Server connection failed.';
        this.setFeedback(msg, 'error');
      } finally {
        this.loading = false;
      }
    },
    setFeedback(msg, type) {
      this.feedback.message = msg;
      this.feedback.type = type;
    },
    logout() {
      this.$router.push('/');
    }
}
</script>

<style scoped>
input::-ms-reveal,
input::-ms-clear {
  display: none;
}

.login-box {
  width: 100%;
  max-width: 420px;
  background: transparent;
  padding: 20px;
}

.login-header { margin-bottom: 30px; text-align: center; }
.login-header h2 { font-size: 32px; font-weight: 800; color: #112a11; margin: 0; letter-spacing: -0.5px; }

.login-form { display: flex; flex-direction: column; gap: 20px; }
.input-group { display: flex; flex-direction: column; gap: 8px; }
.label-row { display: flex; justify-content: space-between; align-items: center; }
.input-group label { font-size: 11px; font-weight: 700; color: #6a8c6a; letter-spacing: 0.05em; }

.input-with-icon { position: relative; display: flex; align-items: center; }
.icon { position: absolute; left: 14px; display: flex; align-items: center; justify-content: center; color: #a0bca0; }

.icon-right { position: absolute; right: 14px; display: flex; align-items: center; justify-content: center; color: #a0bca0; }
.toggle-btn { background: none; border: none; padding: 0; cursor: pointer; outline: none; transition: color 0.2s; }
.toggle-btn:hover { color: #3b7b3b; }

.input-with-icon input {
  width: 100%; padding: 14px 40px; border: 1px solid #d4e8d4; border-radius: 8px;
  background-color: transparent; font-size: 14px; color: #333; transition: all 0.2s; box-sizing: border-box;
}
.input-with-icon input:focus { outline: none; border-color: #3b7b3b; background-color: white; }

.button-group { display: flex; flex-direction: column; gap: 12px; margin-top: 10px; }
button { padding: 14px; border: none; border-radius: 8px; font-size: 15px; font-weight: 700; cursor: pointer; transition: opacity 0.2s; color: white; }
button:active { transform: scale(0.99); }
button:disabled { opacity: 0.7; cursor: not-allowed; }

.btn-login { background-color: #4a90e2; box-shadow: 0 4px 10px rgba(74, 144, 226, 0.2); }
.btn-register { background-color: #3b7b3b; box-shadow: 0 4px 10px rgba(59, 123, 59, 0.2); }

.btn-logout { margin-top: 20px; background-color: #f44336; color: white; border: 1px solid #d32f2f; padding: 10px; border-radius: 8px; cursor: pointer; width: 100%; }

.feedback { padding: 10px; font-size: 13px; text-align: center; border-radius: 6px; }
.success { background: #dcfce7; color: #166534; border: 1px solid #bbf7d0; }
.error { background: #fee2e2; color: #991b1b; border: 1px solid #fecaca; }
</style>