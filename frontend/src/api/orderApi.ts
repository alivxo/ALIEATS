import api from './axiosInstance';

export const orderApi = {
  checkout: (data: {
    delivery_address: string;
    delivery_lat?: number;
    delivery_lng?: number;
    special_instructions?: string;
  }) => api.post('/orders', data).then((r) => r.data),

  getAll: () => api.get('/orders').then((r) => r.data),
  getById: (id: number) => api.get(`/orders/${id}`).then((r) => r.data),
  getStatus: (id: number) => api.get(`/orders/${id}/status`).then((r) => r.data),
  cancel: (id: number) => api.patch(`/orders/${id}/cancel`).then((r) => r.data),
};
