
// API service for learning support system
import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  timeout: 5000,
});

export const getCourses = () => api.get('/courses');
export const getCourse = (id: number | string) => api.get(`/courses/${id}`);
export const getMaterials = (courseId: number | string) => api.get(`/courses/${courseId}/materials`);
