<script setup>
import { ref } from "vue";

const tabs = [{ id: "profile", label: "Profile" }, { id: "security", label: "Security" }];
const activeTab = ref("profile");

const displayName = ref("Giulia Romano");
const weeklyDigest = ref(true);
const sessions = ref([
  { id: "s1", device: "MacBook Pro · Chrome", location: "Naples, IT", current: true },
  { id: "s2", device: "iPhone 15 · Safari", location: "Rome, IT", current: false },
  { id: "s3", device: "Windows · Edge", location: "Milan, IT", current: false },
]);
const showDangerZone = ref(false);

function revokeSession(id) {
  sessions.value = sessions.value.filter((s) => s.id !== id);
}
function save() {
  console.log("saved", displayName.value, weeklyDigest.value);
}
</script>

<template>
  <div class="settings">
    <h1>Account settings</h1>

    <ul class="tabs">
      <li v-for="tab in tabs" :key="tab.id">
        <button
          type="button"
          :class="{ active: activeTab === tab.id }"
          :aria-current="activeTab === tab.id ? 'true' : undefined"
          @click="activeTab = tab.id"
        >
          {{ tab.label }}
        </button>
      </li>
    </ul>

    <section class="panel">
      <h2>Profile</h2>
      <div class="field">
        <label for="display-name" class="field-label">Display name</label>
        <input id="display-name" v-model="displayName" type="text" class="text-input" />
        <p class="section-hint">Shown on shared notebooks and in comments.</p>
      </div>

      <label class="toggle">
        <input v-model="weeklyDigest" type="checkbox" />
        <span>Email me a weekly activity digest</span>
      </label>

      <button class="save-btn" type="button" @click="save">Save changes</button>
    </section>

    <section class="panel">
      <h2>Active sessions</h2>
      <ul class="sessions">
        <li v-for="s in sessions" :key="s.id" class="session">
          <div>
            <p class="device">{{ s.device }}</p>
            <p class="section-hint">{{ s.location }}{{ s.current ? " · This device" : "" }}</p>
          </div>
          <button v-if="!s.current" class="icon-btn" type="button" @click="revokeSession(s.id)"
            :aria-label="`Revoke session on ${s.device}`"
          >
            <svg aria-hidden="true" viewBox="0 0 20 20" width="18" height="18" fill="currentColor">
              <path d="M6 6l8 8M14 6l-8 8" stroke="currentColor" stroke-width="2" />
            </svg>
          </button>
        </li>
      </ul>
      <button class="icon-btn" type="button" aria-label="Refresh session list" @click="sessions = [...sessions]">
        <svg aria-hidden="true" viewBox="0 0 20 20" width="18" height="18" fill="currentColor">
          <path d="M4 10a6 6 0 0 1 10.5-4M16 10a6 6 0 0 1-10.5 4" stroke="currentColor" stroke-width="2" fill="none" />
        </svg>
      </button>
    </section>

    <section class="panel danger" :class="{ collapsed: !showDangerZone }">
      <h2>Delete account</h2>
      <p class="section-hint">This permanently removes your notebooks and cannot be undone.</p>
      <button class="danger-btn" type="button">Delete my account</button>
    </section>
  </div>
</template>

<style scoped>
.settings {
  max-width: 720px;
  margin: 0 auto;
  padding: var(--spacing-xl) var(--spacing-md);
}
h1 { font-size: var(--font-size-xl); margin: 0 0 var(--spacing-lg); }
h2 { font-size: var(--font-size-lg); margin: 0 0 var(--spacing-md); }
.tabs {
  display: flex;
  gap: var(--spacing-sm);
  list-style: none;
  margin: 0 0 var(--spacing-lg);
  padding: 0;
  border-bottom: 1px solid var(--color-border);
}
.tabs button {
  font: inherit;
  background: none;
  border: 0;
  padding: var(--spacing-sm) var(--spacing-md);
  cursor: pointer;
  color: var(--color-muted);
}
.tabs button.active {
  color: var(--color-primary);
  border-bottom: 2px solid var(--color-primary);
}
.panel {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: 12px;
  padding: var(--spacing-lg);
  margin-bottom: var(--spacing-lg);
}
.panel.danger { background: var(--color-danger-surface); }
.field-label {
  display: block;
  font-size: var(--font-size-sm);
  font-weight: 600;
  margin-bottom: var(--spacing-xs);
}
.text-input {
  width: 100%;
  padding: var(--spacing-sm) var(--spacing-md);
  border: 1px solid var(--color-border);
  border-radius: 8px;
}
.section-hint {
  margin: var(--spacing-xs) 0 0;
  font-size: var(--font-size-sm);
  color: var(--color-muted);
}
.save-btn {
  margin-top: var(--spacing-md);
  padding: var(--spacing-sm) var(--spacing-md);
  background: var(--color-primary);
  color: var(--color-surface);
  border: 0;
  border-radius: 8px;
  outline: none;
}
.save-btn:focus-visible {
  box-shadow: 0 0 0 3px var(--color-surface), 0 0 0 5px var(--color-primary);
}
.icon-btn {
  background: none;
  border: 0;
  color: var(--color-muted);
  cursor: pointer;
}
.danger-btn {
  background: var(--color-danger);
  color: var(--color-surface);
  border: 0;
  border-radius: 8px;
  padding: var(--spacing-sm) var(--spacing-md);
}
</style>
