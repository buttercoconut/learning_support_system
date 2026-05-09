<template>
  <div class="dashboard">
    <h2>Student Dashboard</h2>
    <div v-if="loading">Loading courses...</div>
    <div v-else>
      <ul>
        <li v-for="course in courses" :key="course.id">
          <router-link :to="`/course/${course.id}`">{{ course.title }}</router-link>
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import axios from 'axios';

interface Course {
  id: number;
  title: string;
}

const courses = ref<Course[]>([]);
const loading = ref(true);

onMounted(async () => {
  try {
    const res = await axios.get('/api/courses');
    courses.value = res.data;
  } catch (e) {
    console.error('Failed to load courses', e);
  } finally {
    loading.value = false;
  }
});
</script>

<style scoped>
.dashboard {
  padding: 1rem;
}
</style>
