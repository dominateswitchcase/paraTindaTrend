<template>
  <aside class="sidebar">
    <div class="logo-section">
      <div class="logo-container">
        <img src="./icons/CSDC105.png" alt="ParaTinda Logo" class="logo-image">
      </div>
      <div class="brand-info">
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
        {{ link.icon }} {{ link.label }}
      </router-link>
    </nav>

    <!-- Clickable User Profile -->
    <div class="user-profile" @click="openProfileEdit" title="Click to edit profile">
      <div class="avatar">{{ computedInitials }}</div>
      <div class="user-text">
        <p class="user-name">{{ userName }} <span class="edit-icon">✎</span></p>
        <p class="user-role">{{ userRole }}</p>
      </div>
    </div>

    <button class="btn-logout sidebar-logout" @click="handleLogout">Logout</button>

    <!-- Edit Profile Modal -->
    <div v-if="showProfileModal" class="modal-overlay" @click.self="showProfileModal = false">
      <div class="modal-content profile-modal">
        <div class="modal-header">
          <h3>Edit Profile</h3>
          <button class="btn-close" @click="showProfileModal = false">✕</button>
        </div>
        
        <div class="avatar-preview-box">
          <div class="avatar large-avatar">{{ tempInitials }}</div>
        </div>

        <div class="input-group">
          <label>FULL NAME</label>
          <input type="text" v-model="editForm.name" class="form-input" placeholder="Enter your name">
        </div>

        <div class="input-group">
          <label>ACCOUNT ROLE <span class="locked-badge">🔒 Locked</span></label>
          <input type="text" :value="userRole" class="form-input locked-input" disabled title="Only Super Admins can change roles.">
          <p class="hint-text">Contact a System Administrator to request a role change.</p>
        </div>
        
        <button class="btn-primary full-width" @click="saveProfile">Save Changes</button>
      </div>
    </div>
  </aside>
</template>

<script>
import { ref, computed, reactive } from 'vue'
import { useRouter, useRoute } from 'vue-router'

export default {
  name: 'Sidebar',
  setup() {
    const router = useRouter()
    const route = useRoute()
    
    const userName = ref("Aling Nena")
    const userRole = ref("Administrator")
    const showProfileModal = ref(false)
    const editForm = reactive({ name: '' })

    const navLinks = [
      { path: '/dashboard', label: 'Dashboard', icon: '📊' },
      { path: '/inventory', label: 'Inventory', icon: '📦' },
      { path: '/pos-terminal', label: 'POS Terminal', icon: '🛒' },
      { path: '/history', label: 'History', icon: '🕒' }
    ]

    const computedInitials = computed(() => {
      const names = userName.value.trim().split(' ')
      if (names.length >= 2) return (names[0][0] + names[1][0]).toUpperCase()
      if (names.length === 1 && names[0]) return names[0].substring(0, 2).toUpperCase()
      return "??"
    })

    const tempInitials = computed(() => {
      const names = editForm.name.trim().split(' ')
      if (names.length >= 2) return (names[0][0] + names[1][0]).toUpperCase()
      if (names.length === 1 && names[0]) return names[0].substring(0, 2).toUpperCase()
      return "??"
    })

    const isActive = (path) => {
      return route.path === path
    }

    const openProfileEdit = () => {
      editForm.name = userName.value
      showProfileModal.value = true
    }

    const saveProfile = () => {
      if (editForm.name.trim()) {
        userName.value = editForm.name
      }
      showProfileModal.value = false
    }

    const handleLogout = () => {
      router.push('/login')
    }

    return {
      userName,
      userRole,
      showProfileModal,
      editForm,
      navLinks,
      computedInitials,
      tempInitials,
      isActive,
      openProfileEdit,
      saveProfile,
      handleLogout
    }
  }
}
</script>

<style scoped>
/* ==========================================
   SIDEBAR STYLES - MODERN RESPONSIVE DESIGN
   ========================================== */
:root {
  --primary: #0f766e;
  --primary-light: #14b8a6;
  --secondary: #06b6d4;
  --accent: #3b82f6;
  --danger: #ef4444;
  --success: #10b981;
  --warning: #f59e0b;
  --bg-light: #f8fafc;
  --bg-dark: #1e293b;
  --surface: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --border: #e2e8f0;
}

.sidebar {
  width: 260px;
  background: linear-gradient(135deg, var(--primary) 0%, #0d5e5a 100%);
  color: white;
  padding: 20px 15px;
  display: flex;
  flex-direction: column;
  height: 100vh;
  position: fixed;
  left: 0;
  top: 0;
  box-shadow: 2px 0 16px rgba(15, 118, 110, 0.2);
  z-index: 1000;
  overflow-y: auto;
  border-right: 1px solid rgba(255, 255, 255, 0.1);
}

.logo-section {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 28px;
  padding-bottom: 18px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.2);
}

.logo-container {
  flex-shrink: 0;
}

.logo-image {
  width: 48px;
  height: 48px;
  border-radius: 10px;
  background: rgba(255, 255, 255, 0.95);
  padding: 3px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  object-fit: contain;
}

.brand-info {
  flex-grow: 1;
}

.brand-name {
  margin: 0;
  font-size: 18px;
  font-weight: 700;
  letter-spacing: 0.3px;
  color: #ffffff;
}

.brand-tagline {
  margin: 2px 0 0 0;
  font-size: 10px;
  opacity: 0.85;
  letter-spacing: 1.2px;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.8);
}

/* Navigation Links */
.nav-links {
  flex-grow: 1;
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin-bottom: 24px;
}

.nav-item {
  padding: 12px 14px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  font-size: 14px;
  font-weight: 500;
  text-decoration: none;
  color: rgba(255, 255, 255, 0.8);
  display: flex;
  align-items: center;
  gap: 10px;
  border-left: 3px solid transparent;
}

.nav-item:hover {
  background: rgba(255, 255, 255, 0.12);
  color: white;
  transform: translateX(4px);
}

.nav-item.active {
  background: rgba(255, 255, 255, 0.18);
  color: white;
  border-left-color: var(--secondary);
  font-weight: 600;
  box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.1);
}

/* User Profile */
.user-profile {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 10px;
  cursor: pointer;
  margin-bottom: 16px;
  transition: all 0.3s ease;
  border: 1px solid rgba(255, 255, 255, 0.15);
}

.user-profile:hover {
  background: rgba(255, 255, 255, 0.15);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
}

.avatar {
  width: 44px;
  height: 44px;
  background: linear-gradient(135deg, var(--secondary) 0%, var(--accent) 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 15px;
  flex-shrink: 0;
  box-shadow: 0 2px 8px rgba(6, 182, 212, 0.3);
}

.large-avatar {
  width: 80px;
  height: 80px;
  font-size: 32px;
}

.user-text {
  flex-grow: 1;
  min-width: 0;
}

.user-name {
  margin: 0;
  font-size: 13px;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 6px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.edit-icon {
  font-size: 10px;
  opacity: 0.7;
}

.user-role {
  margin: 2px 0 0 0;
  font-size: 11px;
  opacity: 0.75;
}

/* Logout Button */
.btn-logout {
  padding: 11px 15px;
  background: var(--danger);
  border: none;
  border-radius: 8px;
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 13px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  box-shadow: 0 2px 8px rgba(239, 68, 68, 0.3);
}

.btn-logout:hover {
  background: #dc2626;
  transform: translateY(-2px);
  box-shadow: 0 4px 16px rgba(239, 68, 68, 0.4);
}

/* Profile Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(30, 41, 59, 0.6);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
}

.modal-content {
  background: white;
  border-radius: 12px;
  padding: 32px;
  max-width: 400px;
  width: 90%;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
}

.profile-modal {
  text-align: center;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--border);
}

.modal-header h3 {
  margin: 0;
  font-size: 20px;
  color: var(--text-primary);
  font-weight: 700;
}

.btn-close {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: var(--text-secondary);
  transition: all 0.3s ease;
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.btn-close:hover {
  color: var(--text-primary);
  background: var(--bg-light);
  border-radius: 6px;
}

.avatar-preview-box {
  margin: 24px 0;
}

.input-group {
  margin-bottom: 16px;
  text-align: left;
}

.input-group label {
  display: block;
  font-size: 12px;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.form-input {
  width: 100%;
  padding: 11px 12px;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 14px;
  box-sizing: border-box;
  transition: all 0.3s ease;
  background: white;
  color: var(--text-primary);
}

.form-input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(15, 118, 110, 0.1);
  background: white;
}

.locked-input {
  background: var(--bg-light);
  cursor: not-allowed;
}

.locked-badge {
  font-size: 11px;
  margin-left: 6px;
}

.hint-text {
  font-size: 11px;
  color: var(--text-secondary);
  margin-top: 6px;
}

.btn-primary {
  padding: 11px 20px;
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
  border: none;
  border-radius: 8px;
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 14px;
  box-shadow: 0 2px 8px rgba(15, 118, 110, 0.2);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 16px rgba(15, 118, 110, 0.3);
}

.full-width {
  width: 100%;
}

/* Scrollbar Styling */
.sidebar::-webkit-scrollbar {
  width: 6px;
}

.sidebar::-webkit-scrollbar-track {
  background: rgba(255, 255, 255, 0.05);
}

.sidebar::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.2);
  border-radius: 3px;
}

.sidebar::-webkit-scrollbar-thumb:hover {
  background: rgba(255, 255, 255, 0.3);
}

/* Responsive Design */
@media (max-width: 1024px) {
  .sidebar {
    width: 240px;
    padding: 16px 12px;
  }

  .brand-name {
    font-size: 16px;
  }

  .nav-item {
    padding: 10px 12px;
    font-size: 13px;
  }

  .user-profile {
    padding: 10px;
  }

  .avatar {
    width: 40px;
    height: 40px;
    font-size: 14px;
  }
}

@media (max-width: 768px) {
  .sidebar {
    width: 220px;
    padding: 12px 10px;
  }

  .logo-section {
    margin-bottom: 16px;
    padding-bottom: 12px;
  }

  .logo-image {
    width: 40px;
    height: 40px;
  }

  .brand-name {
    font-size: 14px;
  }

  .brand-tagline {
    font-size: 9px;
  }

  .nav-links {
    gap: 4px;
    margin-bottom: 12px;
  }

  .nav-item {
    padding: 9px 10px;
    font-size: 12px;
  }

  .user-profile {
    padding: 8px;
    margin-bottom: 12px;
  }

  .avatar {
    width: 36px;
    height: 36px;
    font-size: 12px;
  }

  .user-name {
    font-size: 12px;
  }

  .user-role {
    font-size: 10px;
  }

  .btn-logout {
    padding: 9px 12px;
    font-size: 11px;
  }

  .modal-content {
    padding: 24px;
  }

  .modal-header h3 {
    font-size: 18px;
  }

  .form-input {
    padding: 10px 11px;
    font-size: 13px;
  }

  .btn-primary {
    padding: 10px 16px;
    font-size: 13px;
  }
}

@media (max-width: 480px) {
  .sidebar {
    width: 70px;
    padding: 8px 6px;
    align-items: center;
  }

  .logo-section {
    margin-bottom: 12px;
    padding-bottom: 8px;
    flex-direction: column;
    gap: 4px;
  }

  .logo-image {
    width: 36px;
    height: 36px;
  }

  .brand-info {
    display: none;
  }

  .nav-item {
    width: 50px;
    height: 50px;
    padding: 0;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    border-left: none;
    border-top: 3px solid transparent;
  }

  .nav-item span:last-child {
    display: none;
  }

  .nav-item.active {
    border-top-color: var(--secondary);
    border-left: none;
  }

  .user-profile {
    width: 50px;
    height: 50px;
    padding: 0;
    margin-bottom: 8px;
  }

  .avatar {
    width: 100%;
    height: 100%;
    font-size: 18px;
  }

  .user-text {
    display: none;
  }

  .btn-logout {
    width: 50px;
    height: 50px;
    padding: 0;
    font-size: 20px;
    border-radius: 8px;
  }
}
</style>
