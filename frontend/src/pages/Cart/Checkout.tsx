import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { MapPin, Receipt, ChevronRight, Loader } from 'lucide-react';
import toast from 'react-hot-toast';
import { useCartStore } from '../../store/cartStore';
import { useAuthStore } from '../../store/authStore';
import { orderApi } from '../../api/orderApi';
import { CartSummary } from '../../types';
import styles from './Checkout.module.css';

export default function Checkout() {
  const { cart, fetchSummary, clearCart } = useCartStore();
  const { user } = useAuthStore();
  const navigate = useNavigate();

  const [summary, setSummary] = useState<CartSummary | null>(null);
  const [loading, setLoading] = useState(false);
  const [address, setAddress] = useState(
    user?.address_line ? `${user.address_line}, ${user.city}, ${user.state}` : ''
  );
  const [instructions, setInstructions] = useState('');

  useEffect(() => {
    if (!cart || cart.items.length === 0) {
      navigate('/');
      return;
    }
    fetchSummary().then(() => {
      import('../../store/cartStore').then(({ useCartStore }) => {
        const s = useCartStore.getState().summary;
        setSummary(s);
      });
    });
  }, []);

  useEffect(() => {
    const s = useCartStore.getState().summary;
    if (s) setSummary(s);
  }, []);

  const loadSummary = async () => {
    const { cartApi } = await import('../../api/cartApi');
    const s = await cartApi.summary();
    setSummary(s);
  };

  useEffect(() => {
    loadSummary();
  }, []);

  const handlePlaceOrder = async () => {
    if (!address.trim()) {
      toast.error('Please enter a delivery address');
      return;
    }
    setLoading(true);
    try {
      const order = await orderApi.checkout({
        delivery_address: address,
        special_instructions: instructions || undefined,
      });
      await clearCart();
      navigate(`/order/${order.id}`);
    } catch (err: any) {
      toast.error(err.response?.data?.detail || 'Checkout failed');
    } finally {
      setLoading(false);
    }
  };

  if (!cart) return null;

  return (
    <div className={styles.page}>
      <div className="container">
        <h1 className={styles.title}>Checkout</h1>

        <div className={styles.layout}>
          {/* Left: Order Summary */}
          <div className={styles.left}>
            <div className={styles.card}>
              <h2 className={styles.cardTitle}>
                <Receipt size={18} /> Order Summary
              </h2>
              <p className={styles.restaurantName}>{cart.restaurant_name}</p>

              <div className={styles.items}>
                {cart.items.map((item) => (
                  <div key={item.id} className={styles.item}>
                    <span className={styles.itemQty}>{item.quantity}x</span>
                    <span className={styles.itemName}>{item.menu_item?.name}</span>
                    <span className={styles.itemTotal}>${item.item_total.toFixed(2)}</span>
                  </div>
                ))}
              </div>

              {summary && (
                <div className={styles.totals}>
                  <div className={styles.totalRow}>
                    <span>Subtotal</span>
                    <span>${summary.subtotal.toFixed(2)}</span>
                  </div>
                  <div className={styles.totalRow}>
                    <span>Delivery Fee</span>
                    <span>
                      {summary.delivery_fee === 0 ? (
                        <span className={styles.free}>FREE</span>
                      ) : (
                        `$${summary.delivery_fee.toFixed(2)}`
                      )}
                    </span>
                  </div>
                  <div className={styles.totalRow}>
                    <span>Tax ({(summary.tax_rate * 100).toFixed(0)}%)</span>
                    <span>${summary.tax_amount.toFixed(2)}</span>
                  </div>
                  <div className={`${styles.totalRow} ${styles.grandTotal}`}>
                    <span>Total</span>
                    <span>${summary.total.toFixed(2)}</span>
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Right: Delivery Details */}
          <div className={styles.right}>
            <div className={styles.card}>
              <h2 className={styles.cardTitle}>
                <MapPin size={18} /> Delivery Details
              </h2>

              <div className="form-group" style={{ marginBottom: '1rem' }}>
                <label className="form-label">Delivery Address *</label>
                <textarea
                  className="form-input"
                  rows={3}
                  placeholder="Enter your full delivery address..."
                  value={address}
                  onChange={(e) => setAddress(e.target.value)}
                  style={{ resize: 'vertical' }}
                />
              </div>

              <div className="form-group" style={{ marginBottom: '1.5rem' }}>
                <label className="form-label">Special Instructions (optional)</label>
                <textarea
                  className="form-input"
                  rows={2}
                  placeholder="Ring the bell, leave at door, etc."
                  value={instructions}
                  onChange={(e) => setInstructions(e.target.value)}
                  style={{ resize: 'vertical' }}
                />
              </div>

              {summary && (
                <div className={styles.orderTotal}>
                  <span>Order Total</span>
                  <span className={styles.orderTotalAmount}>${summary.total.toFixed(2)}</span>
                </div>
              )}

              <button
                className={`btn btn-primary ${styles.placeOrderBtn}`}
                onClick={handlePlaceOrder}
                disabled={loading || !address.trim()}
              >
                {loading ? (
                  <><Loader size={18} className={styles.spin} /> Placing Order...</>
                ) : (
                  <>Place Order <ChevronRight size={18} /></>
                )}
              </button>

              <p className={styles.disclaimer}>
                By placing this order you agree to our terms of service. Payment is collected on delivery.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
