<template>
  <aside :class="['sidebar', { 'collapsed': isCollapsed }]">
    <button class="toggle-btn" @click="isCollapsed = !isCollapsed">
      <span v-if="isCollapsed">❯</span>
      <span v-else>❮</span>
    </button>

    <div class="logo-section">
      <div class="logo-container">
        <img src="./icons/CSDC105.png" alt="Logo" class="logo-image" />
      </div>
      <div class="brand-info" v-if="!isCollapsed">
        <h1 class="brand-name">ParaTinda</h1>
        <p class="brand-tagline">MANAGEMENT SYSTEM</p>
      </div>
    </div>
    
    <nav class="nav-links">
      <router-link 
        v-for="link in navLinks" 
        :key="link.path"
        :to="link.path"
        :class="['nav-item', { active: isActive(link.path) }]"
      >
        <span class="nav-icon">{{ link.icon }}</span>
        <span class="nav-label" v-if="!isCollapsed">{{ link.label }}</span>
      </router-link>
    </nav>

    <div class="user-profile" v-if="!isCollapsed">
      <div class="avatar">AN</div>
      <div class="user-text">
        <p class="user-name">Aling Nena</p>
        <p class="user-role">Administrator</p>
      </div>
    </div>

    <button class="btn-logout" @click="handleLogout">
      <svg v-if="isCollapsed" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path>
        <polyline points="16 17 21 12 16 7"></polyline>
        <line x1="21" y1="12" x2="9" y2="12"></line>
      </svg>
      <span v-else>Logout</span>
    </button>
  </aside>
</template>

<script>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'

export default {
  setup() {
    const isCollapsed = ref(false)
    const router = useRouter()
    const route = useRoute()

    const navLinks = [
      { path: '/dashboard', label: 'Dashboard', icon: '📊' },
      { path: '/inventory', label: 'Inventory', icon: '📦' },
      { path: '/pos-terminal', label: 'POS Terminal', icon: '🛒' },
      { path: '/history', label: 'History', icon: '🕒' }
    ]

    const isActive = (path) => route.path === path
    const handleLogout = () => router.push('/login')

    return { isCollapsed, navLinks, isActive, handleLogout }
  }
}
</script>

<style scoped>
.sidebar {
  width: 260px;
  background-color: #244105;
  color: white;
  display: flex;
  flex-direction: column;
  height: 100vh;
  flex-shrink: 0;
  padding: 20px 15px;
  position: relative;
  transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  z-index: 100;
}

.sidebar.collapsed {
  width: 80px;
}

.toggle-btn {
  position: absolute;
  right: -12px;
  top: 30px;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: #facc15;
  color: #244105;
  border: none;
  cursor: pointer;
  z-index: 110;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 4px rgba(0,0,0,0.2);
}

.logo-section {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 30px;
  overflow: hidden;
}

.logo-image {
  width: 40px;
  height: 40px;
  border-radius: 8px;
  background: white;
  padding: 4px;
  flex-shrink: 0;
}

.brand-name {
  font-size: 18px;
  font-weight: 800;
  margin: 0;
  white-space: nowrap;
}

.brand-tagline {
  font-size: 10px;
  opacity: 0.7;
  margin: 0;
  white-space: nowrap;
}

.nav-links {
  flex: 1;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 12px;
  color: rgba(255, 255, 255, 0.7);
  text-decoration: none;
  border-radius: 8px;
  margin-bottom: 8px;
  transition: all 0.2s ease;
  white-space: nowrap;
}

.nav-item:hover {
  background: rgba(255, 255, 255, 0.1);
  color: white;
}

.nav-item.active {
  background: rgba(255, 255, 255, 0.15);
  color: white;
  border-left: 4px solid #facc15;
}

.user-profile {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 15px;
  background: rgba(0, 0, 0, 0.2);
  border-radius: 12px;
  margin-bottom: 15px;
}

.avatar {
  width: 35px;
  height: 35px;
  background: #facc15;
  color: #244105;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  flex-shrink: 0;
}

.user-name {
  font-size: 14px;
  font-weight: 700;
  margin: 0;
}

.user-role {
  font-size: 11px;
  opacity: 0.6;
  margin: 0;
}

.btn-logout {
  width: 100%;
  padding: 12px;
  background: #ef4444;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background 0.2s;
}

.btn-logout:hover {
  background: #dc2626;
}
</style>