<template>
  <div class="view-container">
    <header class="top-bar">
      <div class="search-bar">
        <input type="text" v-model="searchQuery" placeholder="Search transactions...">
      </div>
      <div class="top-bar-actions">
        <input v-model="filterDate" type="date" class="date-filter">
        <button class="btn-refresh" @click="loadTransactions">Refresh</button>
      </div>
    </header>

    <div class="view-section">
      <div class="history-header">
        <h2>Sales History & Audit Trail</h2>
        <span class="count-pill">{{ filteredTransactions.length }} Records</span>
      </div>

      <!-- PORTRAIT BOX GRID -->
      <div v-if="filteredTransactions.length > 0" class="transactions-grid">
        <div 
          v-for="tx in filteredTransactions" 
          :key="tx.id"
          class="portrait-card"
        >
          <div class="card-header">
            <span class="tx-id">#{{ tx.id }}</span>
            <span class="tx-status">Completed</span>
          </div>
          
          <div class="card-body">
            <div class="date-box">
              <span class="day">{{ formatDate(tx.date, 'day') }}</span>
              <span class="month">{{ formatDate(tx.date, 'month') }}</span>
            </div>
            <div class="item-info">
              <p class="qty">{{ tx.itemCount }} Items</p>
              <p class="total">₱{{ tx.total.toLocaleString() }}</p>
            </div>
          </div>

          <div class="card-footer">
            <button class="btn-details">View Details</button>
          </div>
        </div>
      </div>
      
      <div v-else class="empty-state">No transactions found.</div>
    </div>
  </div>
</template>

<script>
import { ref, computed } from 'vue'

export default {
  setup() {
    const searchQuery = ref('')
    const filterDate = ref('')
    const transactions = ref([
      { id: 1003, date: new Date(), total: 402.08, itemCount: 7 },
      { id: 1002, date: new Date(), total: 184.80, itemCount: 3 },
      { id: 1001, date: new Date(), total: 106.40, itemCount: 3 }
    ])

    const filteredTransactions = computed(() => transactions.value)
    
    const formatDate = (date, type) => {
      if (type === 'day') return date.getDate()
      if (type === 'month') return date.toLocaleString('default', { month: 'short' })
    }

    return { searchQuery, filterDate, filteredTransactions, formatDate }
  }
}
</script>

<style scoped>
.view-container { display: flex; flex-direction: column; width: 100%; }

.top-bar {
  background: white;
  padding: 1rem 2rem;
  display: flex;
  justify-content: space-between;
  border-bottom: 4px solid var(--pt-yellow); /* Brand Yellow */
}

.btn-refresh {
  background: var(--pt-green); /* Brand Green */
  color: white; border: none; padding: 8px 20px; border-radius: 8px; cursor: pointer;
}

.view-section { padding: 2rem; }

/* Grid for Portrait Box Layout */
.transactions-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 1.5rem;
  width: 100%;
}

.portrait-card {
  background: white;
  border-radius: 20px; /* Rounded Box Type */
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  box-shadow: 0 4px 15px rgba(0,0,0,0.05);
  border: 1px solid #eee;
  transition: transform 0.2s;
}

.portrait-card:hover { transform: translateY(-5px); border-color: var(--pt-green); }

.card-header { display: flex; justify-content: space-between; margin-bottom: 1.5rem; }
.tx-id { font-weight: 800; color: #111; }
.tx-status { font-size: 10px; background: #dcfce7; color: #166534; padding: 2px 8px; border-radius: 10px; }

.card-body {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.date-box {
  background: #f1f5f9;
  padding: 8px;
  border-radius: 12px;
  display: flex;
  flex-direction: column;
  align-items: center;
  min-width: 45px;
}

.day { font-size: 1.2rem; font-weight: 800; color: var(--pt-green); }
.month { font-size: 0.7rem; text-transform: uppercase; font-weight: 700; }

.total { font-size: 1.3rem; font-weight: 900; color: #111; margin: 0; }
.qty { font-size: 0.8rem; color: #666; margin: 0; }

.btn-details {
  width: 100%;
  padding: 10px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  font-weight: 700;
  cursor: pointer;
}
</style>