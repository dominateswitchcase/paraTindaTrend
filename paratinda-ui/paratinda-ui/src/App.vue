<template>
  <div class="app-layout">
    <Sidebar v-if="!isLoginPage" />
    <main class="main-body">
      <router-view />
    </main>
  </div>
</template>

<script>
import Sidebar from './components/Sidebar.vue'
import { computed } from 'vue'
import { useRoute } from 'vue-router'

export default {
  components: { Sidebar },
  setup() {
    const route = useRoute()
    const isLoginPage = computed(() => route.path === '/login' || route.path === '/')
    return { isLoginPage }
  }
}
</script>

<style>
:root {
  --pt-green: #244105; 
  --pt-yellow: #facc15;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body, html {
  width: 100vw;
  height: 100vh;
  overflow: hidden;
  background-color: var(--pt-green);
}

.app-layout {
  display: flex;
  width: 100%;
  height: 100%;
  /* This ensures the sidebar can actually move the main-body */
  overflow: hidden; 
}

.main-body {
  flex: 1;
  min-width: 0;
  background-color: #ffffff;
  position: relative;
  overflow-y: auto;
}
</style>