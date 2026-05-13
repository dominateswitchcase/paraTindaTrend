<template>
  <div class="view-container">
    <header class="top-bar">
      <div class="search-container">
        <span class="search-icon">🔍</span>
        <input 
          type="text" 
          v-model="searchQuery" 
          placeholder="Search dashboard..." 
          class="global-search"
        >
      </div>
      <div class="top-bar-actions">
        <div class="cash-drawer">
          <span>💰 ₱ 2,450.75</span>
        </div>
      </div>
    </header>

    <div class="view-section">
      <h2 class="page-label">Dashboard</h2>

      <section class="action-center">
        <h3 class="section-title">Action Center</h3>
        <div class="alerts-wrapper">
          <div class="alert-card critical">
            <div class="alert-icon">⚠️</div>
            <div class="alert-content">
              <span class="alert-title">2 Running Low</span>
              <p class="alert-desc">Critical stock levels detected in your inventory.</p>
            </div>
          </div>
        </div>
      </section>

      <section class="analytics-grid">
        <div class="metric-card">
          <label>TOTAL STOCK</label>
          <p class="value">46</p>
        </div>
        <div class="metric-card">
          <label>TOTAL REVENUE</label>
          <p class="value">₱80.00</p>
        </div>
        <div class="metric-card">
          <label>INVENTORY VALUE</label>
          <p class="value">₱2,386.00</p>
        </div>
      </section>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'

export default {
  name: 'Dashboard',
  setup() {
    const searchQuery = ref('')

    // Returning searchQuery here fixes the "Property does not exist" error
    return {
      searchQuery
    }
  }
}
</script>

<style scoped>
.view-container { 
  width: 100%; 
  display: flex; 
  flex-direction: column; 
}

.top-bar { 
  display: flex; 
  justify-content: space-between; 
  padding: 1rem 2rem;
  border-bottom: 4px solid var(--pt-yellow); 
  background: white;
  align-items: center;
}

.search-container { position: relative; }
.search-icon { 
  position: absolute; 
  left: 15px; 
  top: 50%; 
  transform: translateY(-50%); 
  opacity: 0.5; 
}

.global-search { 
  width: 350px; 
  padding: 10px 15px 10px 45px; 
  border: 1px solid #ddd; 
  border-radius: 25px; /* Consistent roundedness */
  outline: none;
}

.view-section { padding: 2rem; }
.page-label { margin-bottom: 1.5rem; font-weight: 800; color: #244105; font-size: 1.8rem; }

.section-title { 
  font-size: 1.1rem; 
  color: #64748b; 
  margin-bottom: 1rem; 
  font-weight: 700;
}

.alert-card.critical {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  padding: 1.5rem;
  border-radius: 12px;
  background: #fff1f2;
  border: 1px solid #fecaca;
  border-left: 6px solid #ef4444;
  margin-bottom: 2rem;
}

.alert-title { font-weight: 800; color: #991b1b; font-size: 1.1rem; }
.alert-desc { color: #b91c1c; font-size: 0.95rem; margin-top: 4px; }

.analytics-grid { 
  display: grid; 
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); 
  gap: 2rem; 
}

.metric-card { 
  background: white; 
  padding: 2rem; 
  border-radius: 15px; 
  border: 1px solid #e2e8f0;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1); 
}

.metric-card label { 
  font-size: 0.75rem; 
  font-weight: 700; 
  color: #64748b; 
  letter-spacing: 0.05em;
}

.metric-card .value { 
  color: #244105; 
  font-size: 2.2rem; 
  font-weight: 900; 
  margin-top: 0.5rem;
}

.cash-drawer {
  background: #244105;
  color: white;
  padding: 8px 16px;
  border-radius: 8px;
  font-weight: bold;
}
</style>