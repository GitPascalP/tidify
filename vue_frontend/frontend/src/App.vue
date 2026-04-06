<script setup lang="ts">
import Footer from './components/Footer.vue'
import Header from './components/Header.vue'
import HelloWorld from './components/HelloWorld.vue'
import TheWelcome from './components/TheWelcome.vue'

import { ref, onMounted, computed } from 'vue'
import axios from 'axios'

// reactive state
interface Artist {
  id: number
  name: string
}

interface Track {
  id: number
  name: string
  artist: Artist
  album: string
  genre: string
}

interface Playlist {
  id: number
  name: string
  tracks: Track[]
}

const items = ref<Artist[]>([])
const loading = ref(false)
const count = ref(0)
const selectedEntries = ref<string[]>([])
const selectedPlaylists = computed(() => items.value.filter(i => selectedEntries.value.includes(i.name)))

function processCallback() {
  count.value++
}
// lifecycle hooks
onMounted(() => {
  console.log(`The initial count is ${count.value}.`)
})

const api = axios.create({
  baseURL: "http://127.0.0.1:8000/api/", // note trailing slash
  timeout: 10000,
  headers: {
    "Content-Type": "application/json",
  },
})

// helpers for /artists/ endpoints; DRF uses trailing slashes by default
async function getAPIData(api_endpoint: string) {
  try {
    console.log("fetching data from API endpoint:", api_endpoint)
    // avoid leading slash to prevent double-slash in URL
    const response = await api.get(api_endpoint)
    console.log("received response", response)
    return response.data
  } catch (err) {
    console.error("error fetching data from API endpoint", api_endpoint, err)
    throw err
  }
}

async function createItem(payload: { name: string }) {
  try {
    const response = await api.post("selectedPlaylists/", payload)
    return response.data
  } catch (err) {
    console.error("error creating selected playlist", err)
    throw err
  }
}

async function sendSelection() {
  try {
    const payload = { playlistIds: selectedPlaylists.value.map(p => p.name) };
    await api.post("selected-playlists/", payload);
    console.log("sent selection", payload);
  } catch (err) {
    console.error("failed to send playlists", err);
  }
}

onMounted(async () => {
  loading.value = true
  try {
    items.value = await getAPIData("playlists/")
    console.log("items stored in reactive state", items.value)
  } catch (err) {
    // you could set an error reactive variable here if you want to show a message
    console.error("failed to load items on mount", err)
  } finally {
    loading.value = false
  }
})

async function addItem() {
  try {
    const newItem = await createItem({ name: "Test" })
    items.value.push(newItem)
    console.log("added item", newItem)
  } catch (err) {
    console.error("failed to add item", err)
  }
}

</script>

<template>
  <Header />

  <main>
    <div>
      <p> Playlists: </p>
    </div>

    <div v-for="item in items" :key="item.id">
      <input type="checkbox" :id="'artist-' + item.id" :value="item.name" v-model="selectedEntries" />
      <label :for="'artist-' + item.id">
        {{ item.name }}
      </label>
    </div>

    <div>
      <p>Selected Playlists:
        {{ selectedPlaylists }}
      </p>
    </div>

    <div>
      <button @click="sendSelection"> Process </button>
    </div>


    <!-- <div>
      <strong>API Items:</strong>
      <div v-if="loading">loading...</div>
      <div v-else>
        <pre>{{ items }}</pre>
      </div>
      <button @click="addItem">Add test item</button>
    </div> -->

  </main>

  <Footer />

</template>

<style scoped>
header {
  line-height: 1.5;
}

div {
  padding: 0.5rem 1rem;
}

button {
  margin: 0.5rem;
  padding: 0.5rem 1rem;
  border: none;
  background-color: #42b983;
  color: white;
  font-size: 1rem;
  border-radius: 4px;
  align-items: center;
}
</style>
