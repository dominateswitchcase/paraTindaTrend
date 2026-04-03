// This is the main entry point of the application, serving as the authentication portal for admins.
// It features a sidebar with branding and a form for login and registration, providing feedback based on user actions.
//THIS IS THE START UP OF THE CODE

//FIX THE LAYOUT INTO FULL SCREEN


<template>
  <div class="window-wrapper">
    <div class="window-container">

      <!-- Sidebar -->
      <aside class="sidebar">
        <div class="logo-placeholder">
          <div class="paratinda-logo">
              <img src="C:\Users\user\Documents\GitHub\paraTindaTrend\paratinda-ui\paratinda-ui\src\components\icons\CSDC105.png" alt="My Logo">
          </div>
          <div class="logo-text">ParaTinda</div>
          <div class="logo-subtext">Store Management System</div>
        </div>
      </aside>

      <!-- Main Content -->
      <main class="content-area">
        <div class="header-title">Admin Portal</div>

        <form class="form-container" @submit.prevent="handleAuth">

          <div class="input-group">
            <label>Username</label>
            <input 
              v-model="credentials.username"
              type="text"
              placeholder="Enter username"
              required
            />
          </div>

          <div class="input-group">
            <label>Password</label>
            <input 
              v-model="credentials.password"
              type="password"
              placeholder="Enter password"
              required
            />
          </div>

          <!-- Feedback -->
          <div v-if="feedback.message" :class="['feedback', feedback.type]">
            {{ feedback.message }}
          </div>

          <!-- Buttons -->
          <div class="button-group">
            <button type="button" class="btn-login" @click="submit(true)">
              Login
            </button>
            <button type="button" class="btn-register" @click="submit(false)">
              Register New Admin
            </button>
          </div>

        </form>
      </main>

    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'AuthPortal',

  data() {
    return {
      isLogin: true,
      loading: false,
      credentials: {
        username: '',
        password: ''
      },
      feedback: {
        message: '',
        type: ''
      }
    };
  },

  methods: {
    async submit(mode) {
      this.isLogin = mode;
      await this.handleAuth();
    },

    async handleAuth() {
      this.feedback.message = '';

      // Validation
      if (!this.credentials.username || !this.credentials.password) {
        return this.setFeedback('All fields are required.', 'error');
      }

      this.loading = true;

      const endpoint = this.isLogin
        ? '/api/auth/login'
        : '/api/auth/register';

      try {
        const response = await axios.post(
          `http://localhost:5000${endpoint}`,
          this.credentials
        );

        this.setFeedback(response.data.message, 'success');

        // Clear inputs after success
        this.credentials.username = '';
        this.credentials.password = '';

        // Redirect if login
        if (this.isLogin) {
          setTimeout(() => {
            if (this.$router) {
              this.$router.push('/dashboard');
            }
          }, 1000);
        }

      } catch (error) {
        const msg =
          error.response && error.response.data
            ? error.response.data.message
            : 'Server connection failed.';

        this.setFeedback(msg, 'error');
      } finally {
        this.loading = false;
      }
    },

    setFeedback(msg, type) {
      this.feedback.message = msg;
      this.feedback.type = type;
    }
  }
};
</script>

<style scoped>

.paratinda-logo img {
  width: 200px;
  height: 100px;
  margin-bottom: 10px;
}
.window-container {
  width: 700px;
  height: 450px;
}
.window-wrapper {
  font-family: Arial, Tahoma, sans-serif;
  background-color: #f0f0f0;
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
}

/* Layout */
.window-container {
  width: 700px;
  height: 450px;
  background: #f0f0f0;
  border: 1px solid #ccc;
  display: flex;
  box-shadow: 2px 2px 10px rgba(0,0,0,0.2);
}

/* Sidebar */
.sidebar {
  width: 200px;
  background: #f6f5e9;
  border-right: 1px solid #ccc;
  display: flex;
  align-items: center;
  justify-content: center;
}

.logo-text {
  font-size: 22px;
  font-weight: bold;
  color: #d39e00;
}

.logo-subtext {
  font-size: 11px;
  margin-top: 5px;
}

/* Content */
.content-area {
  flex: 1;
  padding: 30px;
}

.header-title {
  font-size: 24px;
  margin-bottom: 20px;
  border-bottom: 1px solid #ccc;
}

/* Form */
.form-container {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.input-group input {
  padding: 8px;
  border: 1px solid #aaa;
}

/* Feedback */
.feedback {
  padding: 6px;
  font-size: 12px;
  text-align: center;
}

.success {
  background: #d4edda;
  color: #155724;
}

.error {
  background: #f8d7da;
  color: #721c24;
}

/* Buttons */
.button-group {
  margin-top: 10px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

button {
  padding: 10px;
  border: none;
  cursor: pointer;
  font-weight: bold;
  color: white;
}

.btn-login {
  background: linear-gradient(to bottom, #5ba4e5, #3488d9);
}

.btn-register {
  background: linear-gradient(to bottom, #6cd988, #48c774);
}

/* Disabled state */
button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>