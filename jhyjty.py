<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ArrowDown, Menu } from '@element-plus/icons-vue'
import { useAuthStore } from '@/stores/auth'
import { useSiteStore } from '@/stores/site'
import { useIsMobile } from '@/composables/useIsMobile'

const auth = useAuthStore()
const siteStore = useSiteStore()
const site = computed(() => siteStore.info)
const router = useRouter()
const isMobile = useIsMobile()
const drawer = ref(false)

onMounted(() => {
  siteStore.load()
})

// Anyone with at least one Display permission gets a shortcut to their first allowed management page
const adminEntryPath = computed(() => auth.firstAdminPath)

function go(to) {
  drawer.value = false
  router.push(to)
}

async function logout() {
  drawer.value = false
  await auth.logout()
  router.replace({ name: 'home' })
}
</script>

<template>
  <el-container class="layout">
    <el-header class="header">
      <div class="header-inner container">
        <router-link
          to="/"
          class="brand"
          :aria-label="`${[site.brandName, site.brandSub].filter(Boolean).join(' ')} หน้าแรก`"
        >
          <img v-if="site.logo?.url" :src="site.logo.url" alt="" class="brand-logo" width="40" height="37" />
          <span class="brand-text">
            <span class="brand-name">{{ site.brandName }}</span>
            <span v-if="site.brandSub" class="brand-sub">{{ site.brandSub }}</span>
          </span>
        </router-link>

        <nav v-if="!isMobile" class="nav" aria-label="เมนูหลัก">
          <router-link to="/" class="nav-link" exact-active-class="current">หน้าแรก</router-link>
          <router-link to="/products" class="nav-link" active-class="current">สินค้า</router-link>
          <router-link to="/about" class="nav-link" active-class="current">เกี่ยวกับเรา</router-link>
          <router-link to="/contact" class="nav-link" active-class="current">ติดต่อเรา</router-link>
          <img
            src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQR9TlUTPX-gJl98gxVaI-0lAQdBshomXr1duqyCgSkRw&s=10"
            class="nav-icon"
          />
        </nav>

        <div class="spacer" />

        <template v-if="!isMobile">
          <el-button v-if="adminEntryPath" plain @click="go(adminEntryPath)">จัดการเว็บไซต์</el-button>
          <el-dropdown v-if="auth.isLoggedIn" trigger="click">
            <span class="user">
              {{ auth.fullName || 'ผู้ใช้' }}
              <el-icon><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item v-if="adminEntryPath" @click="go(adminEntryPath)">
                  หลังบ้าน
                </el-dropdown-item>
                <el-dropdown-item @click="logout">ออกจากระบบ</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
          <el-button v-else @click="go('/login')">เข้าสู่ระบบ</el-button>
        </template>

        <el-button v-else :icon="Menu" circle aria-label="เมนู" @click="drawer = true" />
      </div>
    </el-header>

    <el-main class="main">
      <router-view />
    </el-main>

    <el-footer class="footer">
      <div class="container">© {{ new Date().getFullYear() }} {{ site.footerText || site.brandName }}</div>
    </el-footer>

    <el-drawer v-model="drawer" size="min(280px, 80vw)" title="เมนู" direction="rtl">
      <div class="drawer-links">
        <el-button text @click="go('/')">หน้าแรก</el-button>
        <el-button text @click="go('/products')">สินค้า</el-button>
        <el-button text @click="go('/about')">เกี่ยวกับเรา</el-button>
        <el-button text @click="go('/contact')">ติดต่อเรา</el-button>
        <el-button v-if="adminEntryPath" text type="primary" @click="go(adminEntryPath)">
          จัดการเว็บไซต์
        </el-button>
        <el-button v-if="auth.isLoggedIn" text @click="logout">ออกจากระบบ ({{ auth.fullName }})</el-button>
        <el-button v-else type="primary" @click="go('/login')">เข้าสู่ระบบ</el-button>
      </div>
    </el-drawer>
  </el-container>
</template>

<style scoped>
.layout {
  min-height: 100vh;
}
.header {
  height: 64px;
  padding: 0;
  background: #fff;
  border-bottom: 1px solid var(--fta-concrete);
  position: sticky;
  top: 0;
  z-index: 10;
}
.header-inner {
  height: 100%;
  display: flex;
  align-items: center;
  gap: 28px;
}
.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  text-decoration: none;
  color: var(--fta-navy);
}
.brand-logo {
  height: 37px;
  width: auto;
  max-width: 120px;
  object-fit: contain;
  display: block;
}
.brand-text {
  display: flex;
  flex-direction: column;
  line-height: 1.1;
}
.brand-name {
  font-family: var(--font-display);
  font-size: 1.25rem;
  font-weight: 700;
}
.brand-sub {
  font-size: 0.72rem;
  color: var(--fta-cobalt);
  font-weight: 600;
}
.nav {
  display: flex;
  align-items: center;
  gap: 24px;
}
.nav-link {
  padding: 6px 0;
  color: var(--fta-navy);
  text-decoration: none;
  border-bottom: 3px solid transparent;
}
.nav-link:hover {
  border-bottom-color: var(--fta-concrete);
}
.nav-link.current {
  font-weight: 600;
  border-bottom-color: var(--fta-orange);
}
.nav-icon {
  height: 60px;
  width: auto;
  object-fit: contain;
  display: block;
  flex-shrink: 0;
}
.spacer {
  flex: 1;
}
.user {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  cursor: pointer;
}
.main {
  padding: 0;
  overflow: visible;
}
.footer {
  height: auto;
  padding: 24px 0;
  background: var(--fta-navy);
  color: rgba(255, 255, 255, 0.8);
  font-size: 0.9rem;
}
.drawer-links {
  display: flex;
  flex-direction: column;
  align-items: stretch;
  gap: 8px;
}
.drawer-links :deep(.el-button) {
  margin: 0;
  justify-content: flex-start;
}
</style>
