import { create } from 'zustand';
import { Cart, CartSummary } from '../types';
import { cartApi } from '../api/cartApi';

interface CartStore {
  cart: Cart | null;
  summary: CartSummary | null;
  isOpen: boolean;
  loading: boolean;
  fetchCart: () => Promise<void>;
  fetchSummary: () => Promise<void>;
  addItem: (menuItemId: number, quantity?: number, notes?: string) => Promise<void>;
  updateItem: (itemId: number, quantity: number) => Promise<void>;
  removeItem: (itemId: number) => Promise<void>;
  clearCart: () => Promise<void>;
  openCart: () => void;
  closeCart: () => void;
  itemCount: () => number;
}

export const useCartStore = create<CartStore>((set, get) => ({
  cart: null,
  summary: null,
  isOpen: false,
  loading: false,

  fetchCart: async () => {
    try {
      const cart = await cartApi.get();
      set({ cart });
    } catch {
      set({ cart: null });
    }
  },

  fetchSummary: async () => {
    try {
      const summary = await cartApi.summary();
      set({ summary });
    } catch {
      set({ summary: null });
    }
  },

  addItem: async (menuItemId, quantity = 1, notes) => {
    set({ loading: true });
    try {
      const cart = await cartApi.addItem({ menu_item_id: menuItemId, quantity, special_notes: notes });
      set({ cart, isOpen: true });
    } finally {
      set({ loading: false });
    }
  },

  updateItem: async (itemId, quantity) => {
    const cart = await cartApi.updateItem(itemId, quantity);
    set({ cart });
  },

  removeItem: async (itemId) => {
    const cart = await cartApi.removeItem(itemId);
    set({ cart });
  },

  clearCart: async () => {
    await cartApi.clear();
    set({ cart: null, summary: null });
  },

  openCart: () => set({ isOpen: true }),
  closeCart: () => set({ isOpen: false }),

  itemCount: () => {
    const { cart } = get();
    return cart?.items.reduce((sum, i) => sum + i.quantity, 0) ?? 0;
  },
}));
