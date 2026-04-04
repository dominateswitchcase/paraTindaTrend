<template>
  <div id="app" class="d-flex">
    <nav class="sidebar p-4 shadow-sm">
      <div class="text-center mb-5">
        <h1 class="h4 fw-bold mb-0">PARATINDA</h1>
        <small class="text-muted">Store Management System</small>
      </div>

      <div class="d-grid gap-3">
        <router-link to="/" class="btn btn-outline-primary shadow-sm">Admin Portal</router-link>
        <router-link to="/add-product" class="btn btn-outline-success shadow-sm">Add New Product</router-link>
      </div>

      <div class="mt-auto pt-5">
        <button class="btn btn-danger w-100 mt-5">Exit System</button>
      </div>
    </nav>

    <main class="flex-grow-1 p-5 bg-light">
      <router-view />
    </main>
  </div>
</template>

<style>
/* 1. Global Reset to remove browser margins */
html, body {
  margin: 0;
  padding: 0;
  width: 100%;
  height: 100%;
}

/* 2. Main App Container */
#app {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  min-height: 100vh;
  width: 100vw; /* Full Viewport Width */
}

/* 3. Sidebar stays fixed width but full height */
.sidebar {
  width: 280px;
  min-height: 100vh;
  background-color: #f4f6e1;
  display: flex;
  flex-direction: column; /* Allows the 'Exit' button to stay at bottom */
}

/* 4. Content area fills the rest of the space */
main.flex-grow-1 {
  background-color: #f8f9fa; /* Light grey background for the portal area */
  min-height: 100vh;
}

/* Consistent color-coding */
.btn-primary { background-color: #4a90e2; border: none; }
.btn-success { background-color: #5cb85c; border: none; }
.btn-danger { background-color: #d9534f; border: none; }
</style>