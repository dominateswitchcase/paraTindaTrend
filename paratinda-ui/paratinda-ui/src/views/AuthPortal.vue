<template>
  <div class="auth-page">
    <div class="auth-card">
      <h2 class="auth-title">Admin Portal</h2>

      <form @submit.prevent="handleAuth">
        <div class="form-group">
          <input
            v-model="credentials.username"
            class="form-control"
            placeholder="Username"
            autocomplete="username"
          />
        </div>

        <div class="form-group">
          <input
            v-model="credentials.password"
            type="password"
            class="form-control"
            placeholder="Password"
            autocomplete="current-password"
          />
        </div>

        <div
          v-if="feedback.message"
          :class="['auth-feedback', feedback.type === 'success' ? 'success' : 'error']"
        >
          {{ feedback.message }}
        </div>

        <div class="auth-actions">
          <button
            type="button"
            class="btn btn-primary"
            @click="submit(true)"
          >
            Login
          </button>

          <button
            type="button"
            class="btn btn-success"
            @click="submit(false)"
          >
            Register New Admin
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
import { api } from '../api'

export default {
  data() {
    return {
      isLogin: true,
      credentials: {
        username: '',
        password: ''
      },
      feedback: {
        message: '',
        type: '' // success | error
      }
    }
  },

  methods: {

    submit(mode) {
      this.isLogin = mode
      this.handleAuth()
    },

    async handleAuth() {

      // ✅ Validation
      if (!this.credentials.username || !this.credentials.password) {
        return this.setFeedback("Please fill in all fields.", "error")
      }

      const endpoint = this.isLogin ? 'login' : 'register'

      try {
        const response = await api.post(
          `/api/auth/${endpoint}`,
          this.credentials
        )

        // ✅ Success
        this.setFeedback(response.data.message, "success")

        // Clear inputs
        this.credentials.username = ''
        this.credentials.password = ''

        // Redirect ONLY on login
        if (this.isLogin) {
          setTimeout(() => {
            this.$router.push('/dashboard')
          }, 1000)
        }

      } catch (error) {
        const errorMsg =
          error.response?.data?.message ||
          "Connection failed to Flask/Oracle."

        this.setFeedback(errorMsg, "error")
      }
    },

    setFeedback(msg, type) {
      this.feedback.message = msg
      this.feedback.type = type
    }

  }
}
</script>

<style scoped>
.auth-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 32px;
  background: rgba(14, 165, 233, 0.08);
}

.auth-card {
  width: min(100%, 460px);
  background: var(--surface);
  border-radius: 28px;
  padding: 36px 32px;
  box-shadow: 0 24px 70px rgba(15, 118, 110, 0.12);
  border: 1px solid rgba(15, 118, 110, 0.08);
}

.auth-title {
  margin: 0 0 28px;
  color: var(--text-primary);
  font-size: 28px;
  text-align: center;
  letter-spacing: -0.02em;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.form-control {
  width: 100%;
  padding: 16px 18px;
  font-size: 15px;
  border: 1px solid var(--border);
  border-radius: 16px;
  background: var(--surface-soft);
  color: var(--text-primary);
  transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

.form-control:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 5px rgba(20, 184, 166, 0.12);
  background: var(--surface);
}

.auth-feedback {
  padding: 14px 16px;
  border-radius: 18px;
  font-size: 14px;
  margin-top: 8px;
}

.auth-feedback.success {
  background: #e6ffe6;
  color: #047857;
}

.auth-feedback.error {
  background: #fee2e2;
  color: #b91c1c;
}

.auth-actions {
  display: grid;
  gap: 14px;
  margin-top: 20px;
}

.btn {
  width: 100%;
  padding: 16px 18px;
  border: none;
  border-radius: 16px;
  font-size: 15px;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
}

.btn:hover {
  transform: translateY(-1px);
}

.btn-primary {
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
  color: white;
}

.btn-success {
  background: var(--success);
  color: white;
}

@media (max-width: 640px) {
  .auth-page {
    padding: 20px;
  }

  .auth-card {
    padding: 28px 22px;
    border-radius: 24px;
  }

  .auth-title {
    font-size: 24px;
  }
}
</style>