import api from './axiosInstance';

export const cartApi = {
  get: () => api.get('/cart').then((r) => r.data),
  summary: () => api.get('/cart/summary').then((r) => r.data),
  addItem: (data: { menu_item_id: number; quantity: number; special_notes?: string }) =>
    api.post('/cart/items', data).then((r) => r.data),
  updateItem: (itemId: number, quantity: number) =>
    api.patch(`/cart/items/${itemId}`, { quantity }).then((r) => r.data),
  removeItem: (itemId: number) => api.delete(`/cart/items/${itemId}`).then((r) => r.data),
  clear: () => api.delete('/cart').then((r) => r.data),
};
