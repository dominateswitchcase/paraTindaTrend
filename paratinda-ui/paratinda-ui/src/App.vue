<template>
  <div class="window-wrapper">
    <div class="window-container">

      <aside class="sidebar" v-if="$route.path !== '/'">
        <div class="logo-placeholder">
          <div class="paratinda-logo">
            <img src="./components/icons/CSDC105.png" alt="ParaTinda Logo">
          </div>
          <div class="logo-text">ParaTinda</div>
          <div class="logo-subtext">Store Management System</div>
        </div>

        <nav class="nav-menu">
          <button class="nav-btn" @click="$router.push('/dashboard')">← Back to Portal</button>
          <button class="nav-btn btn-danger" @click="logout">Logout</button>
        </nav>
      </aside>

      <main class="content-area">
        <router-view />
      </main>

    </div>
  </div>
</template>

<script>
export default {
  methods: {
    logout() {
      this.$router.push('/');
    }
  }
}
</script>

<style scoped>
.window-wrapper { font-family: 'Segoe UI', Tahoma, sans-serif; position: absolute; top: 0; left: 0; width: 100vw; min-height: 100vh; background-color: #f4f7f4; margin: 0; padding: 0; display: flex; }
.window-container { display: flex; width: 100%; min-height: 100vh; flex-direction: row; }

.sidebar { width: 300px; background-color: #3b7b3b; color: #ffffff; display: flex; flex-direction: column; align-items: center; padding-top: 80px; flex-shrink: 0; }
.logo-placeholder { display: flex; flex-direction: column; align-items: center; text-align: center; margin-bottom: 40px; }
.paratinda-logo img { width: 100px; height: 100px; margin-bottom: 10px; object-fit: contain; }
.logo-text { font-size: 28px; font-weight: 800; margin: 0; letter-spacing: -0.5px; }
.logo-subtext { color: rgba(255, 255, 255, 0.8); font-weight: 700; text-transform: uppercase; letter-spacing: 0.15em; font-size: 10px; margin-top: 5px; }

.nav-menu { width: 80%; display: flex; flex-direction: column; gap: 10px; margin-top: 20px; }
.nav-btn { width: 100%; padding: 12px; background: transparent; color: rgba(255,255,255,0.8); border: 1px solid rgba(255,255,255,0.2); border-radius: 6px; cursor: pointer; font-family: inherit; font-size: 14px; font-weight: 600; transition: all 0.2s; }
.nav-btn:hover { background-color: rgba(255,255,255,0.1); color: #fff; }
.btn-danger { color: #ff8a8a; border-color: rgba(255, 138, 138, 0.2); }
.btn-danger:hover { background-color: rgba(255, 138, 138, 0.1); color: #ffb3b3; }

.content-area { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 40px; overflow-y: auto; }
</style>