import api from './axiosInstance';

export const userApi = {
  getMe: () => api.get('/users/me').then((r) => r.data),
  updateMe: (data: Partial<{ full_name: string; phone: string; address_line: string; city: string; state: string; zip_code: string }>) =>
    api.patch('/users/me', data).then((r) => r.data),
  uploadAvatar: (file: File) => {
    const form = new FormData();
    form.append('file', file);
    return api.post('/users/me/avatar', form, { headers: { 'Content-Type': 'multipart/form-data' } }).then((r) => r.data);
  },
  deleteAvatar: () => api.delete('/users/me/avatar').then((r) => r.data),
};
