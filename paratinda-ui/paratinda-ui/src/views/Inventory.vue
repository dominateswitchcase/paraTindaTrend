<template>
  <div class="app-layout">
    <Sidebar />
    
    <main class="main-content">
      <!-- Top Bar -->
      <header class="top-bar">
        <div class="search-bar">
          <input type="text" v-model="searchQuery" placeholder="Search products...">
        </div>
        
        <div class="top-bar-actions">
          <select v-model="categoryFilter" class="filter-select">
            <option value="">All Categories</option>
            <option value="GROCERY">Grocery</option>
            <option value="GENERAL">General</option>
          </select>

          <select v-model="sortBy" class="sort-select">
            <option value="alphabetical">Sort: Alphabetical (A-Z)</option>
            <option value="category">Sort: By Category</option>
            <option value="expiry">Sort: Nearest Expiration</option>
          </select>

          <button class="btn-primary" @click="showAddModal = true">+ Add Product</button>
        </div>
      </header>

      <!-- Inventory Content -->
      <div class="view-section">
        <section class="inventory-header">
          <h2>Inventory Management</h2>
          <span class="item-count">{{ filteredInventory.length }} Products Found</span>
        </section>

        <div class="product-grid">
          <div v-for="item in filteredInventory" :key="item.id" :class="['prod-card', { 
            'low-stock-border': item.stock <= 5, 
            'out-of-stock': item.stock === 0,
            'near-expiry': isNearExpiry(item)
          }]">
            <div class="prod-image">
              <img v-if="item.image" :src="item.image" alt="Product image" />
              <span v-else class="img-placeholder">📦</span>
              <span class="stock-badge" :class="{ 'bad': item.stock <= 5 }">{{ item.stock }} Left</span>
              <span v-if="isNearExpiry(item)" class="expiry-badge">⏰ Expiring Soon</span>
            </div>
            <div class="prod-details">
              <span class="grab-category">{{ item.category }}</span>
              <h4>{{ item.name }}</h4>
              <p class="price">₱ {{ item.price }}</p>
              <p v-if="item.category === 'GROCERY'" class="expiry-text">Exp: {{ formatDate(item.expiry) }}</p>
              <button class="btn-edit" @click="openEditModal(item)">Edit / View</button>
            </div>
          </div>
          
          <div v-if="filteredInventory.length === 0" class="empty-state">
            <p>📭 No products match your search.</p>
          </div>
        </div>
      </div>
    </main>

    <!-- Add Product Modal -->
    <div v-if="showAddModal" class="modal-overlay" @click.self="showAddModal = false">
      <div class="modal-content">
        <div class="modal-header">
          <h3>Add New Product</h3>
          <button class="btn-close" @click="showAddModal = false">✕</button>
        </div>
        
        <div class="input-group">
          <label>PRODUCT IMAGE</label>
          <div class="upload-zone" @click="$refs.fileInput.click()">
            <input type="file" ref="fileInput" hidden @change="handleUpload">
            <p v-if="!addForm.uploadPreview">Click to upload photo</p>
            <img v-else :src="addForm.uploadPreview" class="preview-img" />
          </div>
        </div>

        <div class="input-group">
          <label>PRODUCT NAME *</label>
          <input
            v-model="addForm.name"
            type="text"
            class="form-input"
            placeholder="e.g. Lucky Me Pancit"
          >
        </div>

        <div class="row-group">
          <div class="input-group">
            <label>PRICE *</label>
            <input
              v-model.number="addForm.price"
              type="number"
              class="form-input"
              placeholder="0.00"
              min="0"
              step="0.01"
            >
          </div>
          <div class="input-group">
            <label>STOCK *</label>
            <input
              v-model.number="addForm.stock"
              type="number"
              class="form-input"
              placeholder="0"
              min="0"
            >
          </div>
        </div>

        <div class="input-group">
          <label>CATEGORY *</label>
          <select v-model="addForm.category" class="form-select">
            <option value="GROCERY">GROCERY</option>
            <option value="GENERAL">GENERAL</option>
          </select>
        </div>

        <div class="input-group">
          <label v-if="addForm.category === 'GROCERY'">EXPIRATION DATE *</label>
          <label v-else>WARRANTY MONTHS *</label>
          <input
            v-model="addForm.detail_value"
            :type="addForm.category === 'GROCERY' ? 'date' : 'number'"
            class="form-input"
            :placeholder="addForm.category === 'GROCERY' ? 'YYYY-MM-DD' : 'e.g. 12'"
          >
        </div>

        <div v-if="feedback.message" :class="['feedback', feedback.type]">
          {{ feedback.message }}
        </div>

        <button class="btn-primary full-width" @click="addProduct" :disabled="isLoading">
          {{ isLoading ? 'Saving...' : 'Add Product' }}
        </button>
      </div>
    </div>

    <!-- Edit/View Product Modal -->
    <div v-if="showEditModal" class="modal-overlay" @click.self="closeEditModal">
      <div class="modal-content">
        <div class="modal-header">
          <h3>{{ isEditMode ? 'Edit Product' : 'View Product' }}</h3>
          <button class="btn-close" @click="closeEditModal">✕</button>
        </div>
        
        <div class="input-group">
          <label>PRODUCT IMAGE</label>
          <div class="upload-zone" @click="$refs.editFileInput.click()">
            <input type="file" ref="editFileInput" hidden @change="handleEditUpload">
            <p v-if="!editForm.uploadPreview">Click to upload photo</p>
            <img v-else :src="editForm.uploadPreview" class="preview-img" />
          </div>
        </div>

        <div class="input-group">
          <label>PRODUCT NAME</label>
          <input
            v-model="editForm.name"
            type="text"
            class="form-input"
            placeholder="Product name"
          >
        </div>

        <div class="row-group">
          <div class="input-group">
            <label>PRICE</label>
            <input
              v-model.number="editForm.price"
              type="number"
              class="form-input"
              placeholder="0.00"
              min="0"
              step="0.01"
            >
          </div>
          <div class="input-group">
            <label>STOCK</label>
            <input
              v-model.number="editForm.stock"
              type="number"
              class="form-input"
              placeholder="0"
              min="0"
            >
          </div>
        </div>

        <div class="input-group">
          <label>CATEGORY</label>
          <input
            :value="editForm.category"
            type="text"
            class="form-input"
            disabled
          >
        </div>

        <div class="input-group">
          <label v-if="editForm.category === 'GROCERY'">EXPIRATION DATE</label>
          <label v-else>WARRANTY MONTHS</label>
          <input
            v-model="editForm.detail_value"
            :type="editForm.category === 'GROCERY' ? 'date' : 'number'"
            class="form-input"
          >
        </div>

        <div v-if="feedback.message" :class="['feedback', feedback.type]">
          {{ feedback.message }}
        </div>

        <div class="modal-actions">
          <button class="btn-primary" @click="updateProduct" :disabled="isLoading">
            {{ isLoading ? 'Saving...' : 'Save Changes' }}
          </button>
          <button class="btn-danger" @click="deleteProduct" :disabled="isLoading">
            🗑️ Delete
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, reactive, onMounted } from 'vue'
import { api } from '../api'
import Sidebar from '../components/Sidebar.vue'

export default {
  name: 'Inventory',
  components: {
    Sidebar
  },
  setup() {
    const searchQuery = ref('')
    const categoryFilter = ref('')
    const sortBy = ref('alphabetical')
    const showAddModal = ref(false)
    const showEditModal = ref(false)
    const isLoading = ref(false)
    const isEditMode = ref(false)

    const inventory = ref([
      { id: 1, name: 'Lucky Me Pancit Canton', price: 15, stock: 4, category: 'GROCERY', expiry: '2026-05-15', image: null },
      { id: 2, name: 'Coke 1.5L', price: 65, stock: 12, category: 'GENERAL', expiry: '2027-01-01', image: null },
      { id: 3, name: 'Bear Brand 150g', price: 55, stock: 2, category: 'GROCERY', expiry: '2026-05-20', image: null },
      { id: 4, name: 'Skyflakes 10s', price: 55, stock: 20, category: 'GENERAL', expiry: '2026-12-01', image: null },
      { id: 5, name: 'SafeGuard White', price: 42, stock: 8, category: 'GENERAL', expiry: '2028-01-01', image: null }
    ])

    const addForm = reactive({
      name: '',
      price: null,
      stock: null,
      category: 'GROCERY',
      detail_value: '',
      uploadPreview: null
    })

    const editForm = reactive({
      id: null,
      name: '',
      price: null,
      stock: null,
      category: 'GROCERY',
      detail_value: '',
      uploadPreview: null
    })

    const feedback = reactive({ message: '', type: '' })

    const isNearExpiry = (item) => {
      if (item.category !== 'GROCERY' || !item.expiry) return false
      const thirtyDaysOut = new Date(new Date().getTime() + (30 * 24 * 60 * 60 * 1000))
      return new Date(item.expiry) <= thirtyDaysOut
    }

    const formatDate = (dateStr) => {
      if (!dateStr) return 'N/A'
      const date = new Date(dateStr)
      return date.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })
    }

    const filteredInventory = computed(() => {
      let result = [...inventory.value]

      if (searchQuery.value) {
        const q = searchQuery.value.toLowerCase()
        result = result.filter(item => 
          item.name.toLowerCase().includes(q) || 
          item.category.toLowerCase().includes(q)
        )
      }

      if (categoryFilter.value) {
        result = result.filter(item => item.category === categoryFilter.value)
      }

      if (sortBy.value === 'alphabetical') {
        result.sort((a, b) => a.name.localeCompare(b.name))
      } else if (sortBy.value === 'category') {
        result.sort((a, b) => a.category.localeCompare(b.category))
      } else if (sortBy.value === 'expiry') {
        result.sort((a, b) => new Date(a.expiry) - new Date(b.expiry))
      }

      return result
    })

    const setFeedback = (message, type = 'error') => {
      feedback.message = message
      feedback.type = type
      setTimeout(() => {
        feedback.message = ''
        feedback.type = ''
      }, 4000)
    }

    const validateForm = (form) => {
      if (!form.name.trim()) {
        setFeedback('Product name is required.', 'error')
        return false
      }
      if (form.price === null || form.price <= 0) {
        setFeedback('Price must be greater than zero.', 'error')
        return false
      }
      if (form.stock === null || form.stock < 0) {
        setFeedback('Stock quantity must be zero or greater.', 'error')
        return false
      }
      if (!form.detail_value || !form.detail_value.toString().trim()) {
        const fieldName = form.category === 'GROCERY' ? 'Expiration date' : 'Warranty months'
        setFeedback(`${fieldName} is required.`, 'error')
        return false
      }
      return true
    }

    const loadProducts = async () => {
      try {
        const response = await api.get('/api/products')
        inventory.value = response.data.products.map((item) => ({
          id: item.prod_id,
          name: item.name,
          price: item.price,
          stock: item.stock_qty,
          category: item.category,
          expiry: item.detail_value || '',
          image: null
        }))
      } catch (err) {
        console.warn('Could not load backend products:', err)
      }
    }

    const handleUpload = (e) => {
      const file = e.target.files[0]
      if (file) {
        const reader = new FileReader()
        reader.onload = (event) => { addForm.uploadPreview = event.target.result }
        reader.readAsDataURL(file)
      }
    }

    const handleEditUpload = (e) => {
      const file = e.target.files[0]
      if (file) {
        const reader = new FileReader()
        reader.onload = (event) => { editForm.uploadPreview = event.target.result }
        reader.readAsDataURL(file)
      }
    }

    const addProduct = async () => {
      if (!validateForm(addForm)) return

      isLoading.value = true
      try {
        const response = await api.post('/api/products', {
          name: addForm.name,
          price: addForm.price,
          stock: addForm.stock,
          category: addForm.category,
          detail_value: addForm.detail_value
        })
        setFeedback(response.data.message || 'Product added successfully.', 'success')
        addForm.name = ''
        addForm.price = null
        addForm.stock = null
        addForm.category = 'GROCERY'
        addForm.detail_value = ''
        addForm.uploadPreview = null
        showAddModal.value = false
        await loadProducts()
      } catch (err) {
        const message = err.response?.data?.message || 'Failed to add product.'
        setFeedback(message, 'error')
      } finally {
        isLoading.value = false
      }
    }

    const openEditModal = (item) => {
      isEditMode.value = true
      editForm.id = item.id
      editForm.name = item.name
      editForm.price = item.price
      editForm.stock = item.stock
      editForm.category = item.category
      editForm.detail_value = item.expiry
      editForm.uploadPreview = item.image
      showEditModal.value = true
    }

    const closeEditModal = () => {
      showEditModal.value = false
      editForm.id = null
      editForm.name = ''
      editForm.price = null
      editForm.stock = null
      editForm.category = 'GROCERY'
      editForm.detail_value = ''
      editForm.uploadPreview = null
    }

    const updateProduct = async () => {
      if (!validateForm(editForm)) return

      isLoading.value = true
      try {
        const response = await api.put(`/api/products/${editForm.id}`, {
          name: editForm.name,
          price: editForm.price,
          stock: editForm.stock,
          category: editForm.category,
          detail_value: editForm.detail_value
        })
        setFeedback(response.data.message || 'Product updated successfully.', 'success')
        closeEditModal()
        await loadProducts()
      } catch (err) {
        const message = err.response?.data?.message || 'Failed to update product.'
        setFeedback(message, 'error')
      } finally {
        isLoading.value = false
      }
    }

    const deleteProduct = async () => {
      if (!confirm('Are you sure you want to delete this product?')) return

      isLoading.value = true
      try {
        const response = await api.delete(`/api/products/${editForm.id}`)
        setFeedback(response.data.message || 'Product deleted successfully.', 'success')
        closeEditModal()
        await loadProducts()
      } catch (err) {
        const message = err.response?.data?.message || 'Failed to delete product.'
        setFeedback(message, 'error')
      } finally {
        isLoading.value = false
      }
    }

    onMounted(() => {
      loadProducts()
    })

    return {
      searchQuery,
      categoryFilter,
      sortBy,
      showAddModal,
      showEditModal,
      isLoading,
      isEditMode,
      inventory,
      addForm,
      editForm,
      feedback,
      filteredInventory,
      isNearExpiry,
      formatDate,
      handleUpload,
      handleEditUpload,
      addProduct,
      openEditModal,
      closeEditModal,
      updateProduct,
      deleteProduct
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

.filter-select,
.sort-select {
  padding: 10px 12px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 13px;
  background: white;
  cursor: pointer;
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

.inventory-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
}

.inventory-header h2 {
  margin: 0;
  font-size: 24px;
  color: #333;
}

.item-count {
  font-size: 14px;
  color: #999;
}

/* Product Grid */
.product-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 20px;
}

.prod-card {
  background: white;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  transition: all 0.3s ease;
  position: relative;
}

.prod-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.12);
}

.prod-card.low-stock-border {
  border: 2px solid #f39c12;
}

.prod-card.out-of-stock {
  opacity: 0.6;
  border: 2px solid #e74c3c;
}

.prod-card.near-expiry {
  border-left: 4px solid #e74c3c;
}

.prod-image {
  position: relative;
  width: 100%;
  height: 180px;
  background: #f5f5f5;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.prod-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.img-placeholder {
  font-size: 48px;
}

.stock-badge {
  position: absolute;
  top: 10px;
  right: 10px;
  background: #27ae60;
  color: white;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 11px;
  font-weight: bold;
}

.stock-badge.bad {
  background: #e74c3c;
}

.expiry-badge {
  position: absolute;
  top: 10px;
  left: 10px;
  background: #e74c3c;
  color: white;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 11px;
  font-weight: bold;
}

.prod-details {
  padding: 12px;
}

.grab-category {
  display: inline-block;
  font-size: 11px;
  color: #999;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 4px;
}

.prod-details h4 {
  margin: 0 0 8px 0;
  font-size: 14px;
  color: #333;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.price {
  margin: 0 0 8px 0;
  font-size: 16px;
  font-weight: bold;
  color: #27ae60;
}

.expiry-text {
  margin: 0 0 10px 0;
  font-size: 12px;
  color: #999;
}

.btn-edit {
  width: 100%;
  padding: 8px;
  background: #667eea;
  border: none;
  border-radius: 4px;
  color: white;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-edit:hover {
  background: #764ba2;
}

.empty-state {
  grid-column: 1 / -1;
  text-align: center;
  padding: 40px;
  color: #999;
  font-size: 16px;
}

/* Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
}

.modal-content {
  background: white;
  border-radius: 12px;
  padding: 30px;
  max-width: 500px;
  width: 90%;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 15px;
  border-bottom: 2px solid #f0f0f0;
}

.modal-header h3 {
  margin: 0;
  font-size: 20px;
  color: #333;
}

.btn-close {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: #999;
}

.input-group {
  margin-bottom: 15px;
}

.input-group label {
  display: block;
  font-size: 12px;
  font-weight: 700;
  color: #555;
  margin-bottom: 6px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.form-input,
.form-select {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 14px;
  box-sizing: border-box;
}

.form-input:focus,
.form-select:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.form-input:disabled {
  background: #f5f5f5;
  cursor: not-allowed;
}

.upload-zone {
  border: 2px dashed #ddd;
  border-radius: 8px;
  padding: 30px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  background: #fafafa;
}

.upload-zone:hover {
  border-color: #667eea;
  background: #f0f4ff;
}

.upload-zone p {
  margin: 0;
  color: #999;
  font-size: 14px;
}

.preview-img {
  max-width: 100%;
  max-height: 200px;
  border-radius: 6px;
}

.row-group {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 15px;
}

.feedback {
  padding: 10px 15px;
  border-radius: 6px;
  margin-bottom: 15px;
  font-size: 13px;
}

.feedback.error {
  background: #ffe6e6;
  color: #c0392b;
}

.feedback.success {
  background: #e6ffe6;
  color: #27ae60;
}

.modal-actions {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.btn-danger {
  flex: 1;
  padding: 10px 20px;
  background: #e74c3c;
  border: none;
  border-radius: 6px;
  color: white;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 14px;
}

.btn-danger:hover {
  background: #c0392b;
  transform: translateY(-2px);
}

.btn-primary {
  flex: 1;
}

.full-width {
  width: 100%;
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

.modal-content::-webkit-scrollbar {
  width: 8px;
}

.modal-content::-webkit-scrollbar-track {
  background: #f0f0f0;
}

.modal-content::-webkit-scrollbar-thumb {
  background: #ddd;
  border-radius: 4px;
}
</style>
