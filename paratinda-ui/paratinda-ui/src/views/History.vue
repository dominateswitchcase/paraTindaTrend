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
            items: tx.items || [],
            subtotal: tx.subtotal || 0,
            tax: tx.tax_amount || 0,
            total: tx.total_amount || 0,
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
  height: 100vh;
  width: 100%;
  background: #f5f5f5;
}

.main-content {
  margin-left: 250px;
  flex-grow: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

/* Top Bar */
.top-bar {
  background: white;
  padding: 15px 25px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #ddd;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  gap: 15px;
}

.search-bar {
  flex-grow: 1;
}

.search-bar input {
  width: 100%;
  max-width: 400px;
  padding: 10px 15px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 14px;
}

.search-bar input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.top-bar-actions {
  display: flex;
  gap: 12px;
  align-items: center;
}

.date-filter {
  padding: 10px 12px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 13px;
  background: white;
  cursor: pointer;
}

.date-filter:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.btn-primary {
  padding: 10px 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 6px;
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 14px;
  white-space: nowrap;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

/* Main View */
.view-section {
  flex-grow: 1;
  overflow-y: auto;
  padding: 25px;
}

.history-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
}

.history-header h2 {
  margin: 0;
  font-size: 24px;
  color: #333;
}

.transaction-count {
  font-size: 14px;
  color: #999;
}

.empty-state {
  text-align: center;
  padding: 60px 20px;
  color: #999;
  font-size: 16px;
}

/* Transactions List */
.transactions-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.transaction-card {
  background: white;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
  cursor: pointer;
}

.transaction-card:hover {
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1);
}

.transaction-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  background: #f9f9f9;
  border-bottom: 1px solid #eee;
  gap: 15px;
}

.transaction-main-info {
  flex: 1;
  display: flex;
  align-items: center;
  gap: 15px;
}

.transaction-number {
  font-weight: bold;
  color: #333;
  font-size: 14px;
  min-width: 70px;
}

.transaction-date {
  color: #999;
  font-size: 13px;
}

.transaction-summary {
  display: flex;
  align-items: center;
  gap: 20px;
  flex-shrink: 0;
}

.item-count {
  font-size: 13px;
  color: #999;
}

.transaction-total {
  font-size: 16px;
  font-weight: bold;
  color: #27ae60;
  min-width: 120px;
  text-align: right;
}

.expand-icon {
  background: none;
  border: none;
  font-size: 12px;
  color: #999;
  cursor: pointer;
  transition: all 0.3s ease;
  width: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.expand-icon.expanded {
  transform: rotate(0deg);
}

/* Transaction Details */
.transaction-details {
  padding: 20px;
  background: #fafafa;
  border-top: 1px solid #eee;
}

.details-section {
  margin-bottom: 20px;
}

.details-section:last-child {
  margin-bottom: 0;
}

.details-section h4 {
  margin: 0 0 12px 0;
  font-size: 13px;
  color: #555;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.items-list {
  background: white;
  border-radius: 6px;
  padding: 12px;
  border: 1px solid #eee;
}

.detail-item {
  padding: 10px 0;
  border-bottom: 1px solid #f0f0f0;
}

.detail-item:last-child {
  border-bottom: none;
  padding-bottom: 0;
}

.item-name {
  font-size: 14px;
  font-weight: 600;
  color: #333;
  margin-bottom: 4px;
}

.item-specs {
  display: flex;
  gap: 15px;
  font-size: 12px;
  color: #999;
}

.item-subtotal {
  font-weight: bold;
  color: #27ae60;
  margin-left: auto;
}

.summary-detail {
  background: white;
  border-radius: 6px;
  padding: 12px;
  border: 1px solid #eee;
}

.summary-row {
  display: flex;
  justify-content: space-between;
  padding: 8px 0;
  font-size: 13px;
  border-bottom: 1px solid #f0f0f0;
}

.summary-row:last-child {
  border-bottom: none;
}

.summary-row.total {
  font-size: 15px;
  font-weight: bold;
  color: #333;
  border-top: 1px solid #eee;
  padding-top: 12px;
  margin-top: 8px;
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
  max-height: 500px;
}

/* Scrollbar */
.view-section::-webkit-scrollbar {
  width: 8px;
}

.view-section::-webkit-scrollbar-track {
  background: #f0f0f0;
}

.view-section::-webkit-scrollbar-thumb {
  background: #ddd;
  border-radius: 4px;
}

.view-section::-webkit-scrollbar-thumb:hover {
  background: #bbb;
}
</style>
