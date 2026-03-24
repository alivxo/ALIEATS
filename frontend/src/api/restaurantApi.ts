import api from './axiosInstance';

export const restaurantApi = {
  search: (lat: number, lng: number, radius = 2000, q = '') =>
    api.get('/restaurants', { params: { lat, lng, radius, q } }).then((r) => r.data),

  getById: (id: number) => api.get(`/restaurants/${id}`).then((r) => r.data),

  getMenu: (id: number) => api.get(`/restaurants/${id}/menu`).then((r) => r.data),

  // Photos from OSM are now direct Unsplash URLs — just return as-is
  photoUrl: (photoRef: string, _maxWidth = 800) => photoRef,
};
