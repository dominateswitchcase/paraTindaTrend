<template>
  <div class="app-layout">
    <Sidebar />
    
    <main class="main-content">
      <!-- Top Bar -->
      <header class="top-bar">
        <div class="search-bar">
          <input type="text" v-model="searchQuery" placeholder="Search transactions...">
        </div>
        
        <div class="top-bar-actions">
          <input 
            v-model="filterDate"
            type="date"
            class="date-filter"
            placeholder="Filter by date"
          >
          <button class="btn-primary" @click="loadTransactions">🔄 Refresh</button>
        </div>
      </header>

      <!-- History Content -->
      <div class="view-section">
        <section class="history-header">
          <h2>Sales History & Audit Trail</h2>
          <span class="transaction-count">{{ filteredTransactions.length }} Transactions</span>
        </section>

        <div v-if="filteredTransactions.length === 0" class="empty-state">
          <p>📭 No transactions found.</p>
        </div>

        <div v-else class="transactions-list">
          <div 
            v-for="(transaction, index) in filteredTransactions" 
            :key="transaction.id"
            :class="['transaction-card', { 'expanded': expandedTransaction === transaction.id }]"
            @click="toggleExpanded(transaction.id)"
          >
            <div class="transaction-header">
              <div class="transaction-main-info">
                <span class="transaction-number">#{{ transaction.id }}</span>
                <span class="transaction-date">{{ formatDateTime(transaction.date) }}</span>
              </div>
              <div class="transaction-summary">
                <span class="item-count">{{ transaction.itemCount }} items</span>
                <span class="transaction-total">₱{{ transaction.total.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
              </div>
              <button class="expand-icon" :class="{ 'expanded': expandedTransaction === transaction.id }">
                {{ expandedTransaction === transaction.id ? '▼' : '▶' }}
              </button>
            </div>

            <!-- Expanded Details -->
            <transition name="expand">
              <div v-if="expandedTransaction === transaction.id" class="transaction-details">
                <div class="details-section">
                  <h4>Items Sold:</h4>
                  <div class="items-list">
                    <div v-for="item in transaction.items" :key="item.id" class="detail-item">
                      <div class="item-name">{{ item.name }}</div>
                      <div class="item-specs">
                        <span>Qty: {{ item.quantity }}</span>
                        <span>₱{{ item.price }} each</span>
                        <span class="item-subtotal">₱{{ (item.quantity * item.price).toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
                      </div>
                    </div>
                  </div>
                </div>

                <div class="details-section">
                  <h4>Transaction Summary:</h4>
                  <div class="summary-detail">
                    <div class="summary-row">
                      <span>Subtotal:</span>
                      <span>₱{{ transaction.subtotal.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
                    </div>
                    <div class="summary-row">
                      <span>Tax (12%):</span>
                      <span>₱{{ transaction.tax.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
                    </div>
                    <div class="summary-row total">
                      <span>Total:</span>
                      <span>₱{{ transaction.total.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
                    </div>
                    <div class="summary-row">
                      <span>Payment Method:</span>
                      <span>{{ transaction.paymentMethod }}</span>
                    </div>
                    <div v-if="transaction.amountPaid" class="summary-row">
                      <span>Amount Paid:</span>
                      <span>₱{{ transaction.amountPaid.toLocaleString(undefined, {minimumFractionDigits: 2}) }}</span>
                    </div>
                  </div>
                </div>
              </div>
            </transition>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { api } from '../api'
import Sidebar from '../components/Sidebar.vue'

export default {
  name: 'History',
  components: {
    Sidebar
  },
  setup() {
    const searchQuery = ref('')
    const filterDate = ref('')
    const expandedTransaction = ref(null)
    const isLoading = ref(false)

    const transactions = ref([
      {
        id: 1001,
        date: new Date('2026-05-13T10:45:00'),
        items: [
          { id: 1, name: 'Lucky Me Pancit Canton', quantity: 2, price: 15 },
          { id: 2, name: 'Coke 1.5L', quantity: 1, price: 65 }
        ],
        subtotal: 95,
        tax: 11.40,
        total: 106.40,
        paymentMethod: 'CASH',
        amountPaid: 110
      },
      {
        id: 1002,
        date: new Date('2026-05-13T11:20:00'),
        items: [
          { id: 3, name: 'Bear Brand 150g', quantity: 3, price: 55 }
        ],
        subtotal: 165,
        tax: 19.80,
        total: 184.80,
        paymentMethod: 'CARD',
        amountPaid: 184.80
      },
      {
        id: 1003,
        date: new Date('2026-05-13T14:15:00'),
        items: [
          { id: 4, name: 'Skyflakes 10s', quantity: 5, price: 55 },
          { id: 5, name: 'SafeGuard White', quantity: 2, price: 42 }
        ],
        subtotal: 359,
        tax: 43.08,
        total: 402.08,
        paymentMethod: 'CASH',
        amountPaid: 410
      }
    ])

    const filteredTransactions = computed(() => {
      let result = [...transactions.value]

      if (searchQuery.value) {
        const q = searchQuery.value.toLowerCase()
        result = result.filter(tx => 
          tx.id.toString().includes(q) ||
          tx.items.some(item => item.name.toLowerCase().includes(q))
        )
      }

      if (filterDate.value) {
        const filterDateObj = new Date(filterDate.value)
        result = result.filter(tx => {
          const txDate = new Date(tx.date)
          return txDate.toDateString() === filterDateObj.toDateString()
        })
      }

      // Sort by newest first
      return result.sort((a, b) => new Date(b.date) - new Date(a.date))
    })

    // Add computed properties for each transaction
    const enrichTransactions = () => {
      transactions.value.forEach(tx => {
        tx.itemCount = tx.items.reduce((sum, item) => sum + item.quantity, 0)
      })
    }

    const formatDateTime = (date) => {
      if (typeof date === 'string') {
        date = new Date(date)
      }
      return date.toLocaleString('en-US', {
        month: 'short',
        day: 'numeric',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
        hour12: true
      })
    }

    const toggleExpanded = (transactionId) => {
      expandedTransaction.value = expandedTransaction.value === transactionId ? null : transactionId
    }

    const loadTransactions = async () => {
      isLoading.value = true
      try {
        const response = await api.get('/api/transactions')
        if (response.data.transactions) {
          transactions.value = response.data.transactions.map(tx => ({
            id: tx.id,
            date: new Date(tx.date),
            items: (tx.items || []).map(item => ({
              id: item.item_id,
              name: item.product_name,
              quantity: item.quantity,
              price: item.unit_price
            })),
            subtotal: tx.total_amount - tx.tax_amount,
            tax: tx.tax_amount,
            total: tx.total_amount,
            paymentMethod: tx.payment_method || 'UNKNOWN',
            amountPaid: tx.amount_paid || null
          }))
          enrichTransactions()
        }
      } catch (err) {
        console.warn('Could not load transactions:', err)
      } finally {
        isLoading.value = false
      }
    }

    onMounted(() => {
      enrichTransactions()
      loadTransactions()
    })

    return {
      searchQuery,
      filterDate,
      expandedTransaction,
      isLoading,
      transactions,
      filteredTransactions,
      formatDateTime,
      toggleExpanded,
      loadTransactions
    }
  }
}
</script>

<style scoped>
/* Layout */
.app-layout {
  display: flex;
  min-height: 100vh;
  width: 100%;
  background: var(--bg);
}

.main-content {
  margin-left: 260px;
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

/* Top Bar */
.top-bar {
  background: var(--surface);
  padding: 20px 28px;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 14px;
  border-bottom: 1px solid var(--border);
  box-shadow: 0 15px 30px rgba(15, 118, 110, 0.08);
}

.search-bar {
  flex: 1;
  min-width: 240px;
}

.search-bar input {
  width: 100%;
  max-width: 520px;
  padding: 14px 16px;
  border: 1px solid var(--border);
  border-radius: 14px;
  font-size: 14px;
  background: var(--surface-soft);
  color: var(--text-primary);
  transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

.search-bar input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 4px rgba(20, 184, 166, 0.12);
  background: var(--surface);
}

.top-bar-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
}

.date-filter {
  padding: 12px 14px;
  border: 1px solid var(--border);
  border-radius: 14px;
  font-size: 14px;
  background: var(--surface);
  color: var(--text-primary);
  cursor: pointer;
}

.date-filter:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 4px rgba(20, 184, 166, 0.12);
}

.btn-primary {
  padding: 12px 24px;
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
  border: none;
  border-radius: 14px;
  color: white;
  font-weight: 700;
  cursor: pointer;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
  font-size: 14px;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 16px 30px rgba(15, 118, 110, 0.16);
}

/* Main View */
.view-section {
  flex: 1;
  overflow-y: auto;
  padding: 28px;
  box-sizing: border-box;
}

.history-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  margin-bottom: 28px;
}

.history-header h2 {
  margin: 0;
  font-size: 26px;
  color: var(--text-primary);
}

.transaction-count {
  font-size: 14px;
  color: var(--text-secondary);
}

.empty-state {
  text-align: center;
  padding: 60px 20px;
  color: var(--text-secondary);
  font-size: 16px;
}

/* Transactions List */
.transactions-list {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.transaction-card {
  background: var(--surface);
  border-radius: 22px;
  overflow: hidden;
  box-shadow: var(--shadow);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  cursor: pointer;
}

.transaction-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 24px 55px rgba(15, 118, 110, 0.15);
}

.transaction-header {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding: 20px 24px;
  background: var(--surface-soft);
  border-bottom: 1px solid var(--border);
}

.transaction-main-info {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 16px;
}

.transaction-number {
  font-weight: 700;
  color: var(--text-primary);
  font-size: 15px;
}

.transaction-date {
  color: var(--text-secondary);
  font-size: 14px;
}

.transaction-summary {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 14px;
}

.item-count {
  font-size: 14px;
  color: var(--text-secondary);
}

.transaction-total {
  font-size: 16px;
  font-weight: 700;
  color: var(--success);
  min-width: 120px;
  text-align: right;
}

.expand-icon {
  background: none;
  border: none;
  font-size: 14px;
  color: var(--text-secondary);
  cursor: pointer;
  transition: transform 0.25s ease;
}

.expand-icon.expanded {
  transform: rotate(90deg);
}

/* Transaction Details */
.transaction-details {
  padding: 22px;
  background: var(--surface-soft);
  border-top: 1px solid var(--border);
}

.details-section {
  margin-bottom: 22px;
}

.details-section:last-child {
  margin-bottom: 0;
}

.details-section h4 {
  margin: 0 0 14px 0;
  font-size: 13px;
  color: var(--text-primary);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.items-list,
.summary-detail {
  background: var(--surface);
  border-radius: 16px;
  padding: 18px;
  border: 1px solid var(--border);
}

.detail-item {
  padding: 12px 0;
  border-bottom: 1px solid #f0f5f5;
}

.detail-item:last-child {
  border-bottom: none;
  padding-bottom: 0;
}

.item-name {
  font-size: 14px;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 6px;
}

.item-specs {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  font-size: 13px;
  color: var(--text-secondary);
}

.item-subtotal {
  font-weight: 700;
  color: var(--success);
  margin-left: auto;
}

.summary-row {
  display: flex;
  justify-content: space-between;
  padding: 12px 0;
  font-size: 14px;
  color: var(--text-secondary);
  border-bottom: 1px solid #f0f5f5;
}

.summary-row:last-child {
  border-bottom: none;
}

.summary-row.total {
  font-size: 15px;
  font-weight: 700;
  color: var(--text-primary);
  border-top: 1px solid #f0f5f5;
  padding-top: 14px;
  margin-top: 10px;
}

/* Animations */
.expand-enter-active,
.expand-leave-active {
  transition: all 0.3s ease;
}

.expand-enter-from,
.expand-leave-to {
  opacity: 0;
  max-height: 0;
}

.expand-enter-to,
.expand-leave-from {
  opacity: 1;
  max-height: 800px;
}

/* Scrollbar */
.view-section::-webkit-scrollbar {
  width: 8px;
}

.view-section::-webkit-scrollbar-track {
  background: transparent;
}

.view-section::-webkit-scrollbar-thumb {
  background: var(--border);
  border-radius: 4px;
}

.view-section::-webkit-scrollbar-thumb:hover {
  background: #aac0bf;
}

@media (max-width: 1024px) {
  .main-content {
    margin-left: 0;
  }

  .top-bar {
    padding: 18px 22px;
  }

  .view-section {
    padding: 22px;
  }
}

@media (max-width: 768px) {
  .top-bar {
    flex-direction: column;
    align-items: stretch;
  }

  .transaction-summary {
    width: 100%;
    justify-content: space-between;
  }

  .transaction-header {
    padding: 18px 20px;
  }
}

@media (max-width: 560px) {
  .transaction-header {
    flex-direction: column;
    align-items: stretch;
  }

  .transaction-total {
    min-width: auto;
    text-align: left;
  }
}
</style>
