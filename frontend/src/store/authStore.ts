import { create } from 'zustand';
import { User } from '../types';

interface AuthStore {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  login: (token: string, user: User) => void;
  logout: () => void;
  updateUser: (user: User) => void;
}

const savedToken = localStorage.getItem('alieats_token');
const savedUser = localStorage.getItem('alieats_user');

export const useAuthStore = create<AuthStore>((set) => ({
  token: savedToken,
  user: savedUser ? JSON.parse(savedUser) : null,
  isAuthenticated: !!savedToken,

  login: (token, user) => {
    localStorage.setItem('alieats_token', token);
    localStorage.setItem('alieats_user', JSON.stringify(user));
    set({ token, user, isAuthenticated: true });
  },

  logout: () => {
    localStorage.removeItem('alieats_token');
    localStorage.removeItem('alieats_user');
    set({ token: null, user: null, isAuthenticated: false });
  },

  updateUser: (user) => {
    localStorage.setItem('alieats_user', JSON.stringify(user));
    set({ user });
  },
}));
