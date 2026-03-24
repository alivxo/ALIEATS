export interface User {
  id: number;
  email: string;
  full_name: string;
  phone?: string;
  avatar_url?: string;
  address_line?: string;
  city?: string;
  state?: string;
  zip_code?: string;
}

export interface AuthState {
  user: User | null;
  token: string | null;
}

export interface Restaurant {
  id: number;
  google_place_id: string;
  name: string;
  address?: string;
  latitude?: number;
  longitude?: number;
  phone?: string;
  website?: string;
  food_type?: string;
  price_level?: number;
  rating?: number;
  total_ratings?: number;
  photo_reference?: string;
  is_open_now?: boolean;
  opening_hours?: string[];
  photos?: string[];
}

export interface MenuItem {
  id: number;
  restaurant_id: number;
  name: string;
  description?: string;
  price: number;
  category?: string;
  image_url?: string;
  ingredients?: string;
  is_available: boolean;
}

export interface CartItem {
  id: number;
  menu_item_id: number;
  quantity: number;
  unit_price: number;
  special_notes?: string;
  menu_item?: MenuItem;
  item_total: number;
}

export interface Cart {
  id: number;
  restaurant_id: number;
  restaurant_name?: string;
  items: CartItem[];
  subtotal: number;
}

export interface CartSummary {
  subtotal: number;
  tax_amount: number;
  delivery_fee: number;
  total: number;
  tax_rate: number;
}

export interface OrderItem {
  id: number;
  menu_item_id: number;
  item_name: string;
  quantity: number;
  unit_price: number;
  subtotal: number;
}

export interface Order {
  id: number;
  restaurant_id: number;
  restaurant_name?: string;
  status: string;
  subtotal: number;
  tax_amount: number;
  delivery_fee: number;
  total_amount: number;
  delivery_address: string;
  delivery_lat?: number;
  delivery_lng?: number;
  estimated_minutes?: number;
  driver_lat?: number;
  driver_lng?: number;
  special_instructions?: string;
  placed_at?: string;
  items: OrderItem[];
}

export interface OrderStatus {
  id: number;
  status: string;
  estimated_minutes?: number;
  driver_lat?: number;
  driver_lng?: number;
  restaurant_lat?: number;
  restaurant_lng?: number;
  delivery_lat?: number;
  delivery_lng?: number;
}
