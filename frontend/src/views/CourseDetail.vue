<template>
  <div class="course-detail">
    <h2>{{ course.title }}</h2>
    <p>{{ course.description }}</p>
    <h3>Materials</h3>
    <ul>
      <li v-for="material in course.materials" :key="material.id">
        {{ material.title }} ({{ material.type }})
      </li>
    </ul>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import axios from 'axios';

const route = useRoute();
const courseId = route.params.id as string;

const course = ref({
  title: '',
  description: '',
  materials: [] as Array<{ id: number; title: string; type: string }>,
});

onMounted(async () => {
  const res = await axios.get(`/api/courses/${courseId}`);
  course.value = res.data;
});
</script>

<style scoped>
.course-detail {
  padding: 1rem;
}
</style>
