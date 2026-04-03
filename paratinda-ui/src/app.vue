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
/* Matching the visual identity of ParaTinda [cite: 72] */
.sidebar {
  width: 280px;
  min-height: 100vh;
  background-color: #f4f6e1; /* Side Navigation Branding Color [cite: 78] */
}

/* Consistent color-coding for actions [cite: 84, 271] */
.btn-primary { background-color: #4a90e2; border: none; } /* Login/View [cite: 82] */
.btn-success { background-color: #5cb85c; border: none; } /* Register/Add [cite: 84] */
.btn-danger { background-color: #d9534f; border: none; }  /* Delete/Exit [cite: 249, 274] */

#app {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}
</style>