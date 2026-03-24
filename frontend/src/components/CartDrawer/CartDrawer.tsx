import { useNavigate } from 'react-router-dom';
import { X, Plus, Minus, Trash2, ShoppingBag } from 'lucide-react';
import { useCartStore } from '../../store/cartStore';
import { useAuthStore } from '../../store/authStore';
import styles from './CartDrawer.module.css';

export default function CartDrawer() {
  const { cart, isOpen, closeCart, updateItem, removeItem } = useCartStore();
  const { isAuthenticated } = useAuthStore();
  const navigate = useNavigate();

  const handleCheckout = () => {
    closeCart();
    navigate('/checkout');
  };

  if (!isOpen) return null;

  return (
    <>
      <div className={styles.overlay} onClick={closeCart} />
      <aside className={styles.drawer}>
        <div className={styles.header}>
          <h2 className={styles.title}>
            <ShoppingBag size={20} /> Your Cart
          </h2>
          <button className={styles.closeBtn} onClick={closeCart}>
            <X size={20} />
          </button>
        </div>

        {!isAuthenticated ? (
          <div className={styles.empty}>
            <p>Sign in to see your cart</p>
            <button className="btn btn-primary" onClick={() => { closeCart(); navigate('/login'); }}>
              Sign In
            </button>
          </div>
        ) : !cart || cart.items.length === 0 ? (
          <div className={styles.empty}>
            <ShoppingBag size={48} className={styles.emptyIcon} />
            <p>Your cart is empty</p>
            <button className="btn btn-secondary" onClick={closeCart}>Browse Restaurants</button>
          </div>
        ) : (
          <>
            <div className={styles.restaurantName}>{cart.restaurant_name}</div>

            <div className={styles.items}>
              {cart.items.map((item) => (
                <div key={item.id} className={styles.item}>
                  {item.menu_item?.image_url && (
                    <img src={item.menu_item.image_url} alt={item.menu_item?.name} className={styles.itemImg} />
                  )}
                  <div className={styles.itemInfo}>
                    <span className={styles.itemName}>{item.menu_item?.name}</span>
                    {item.special_notes && (
                      <span className={styles.itemNote}>{item.special_notes}</span>
                    )}
                    <span className={styles.itemPrice}>${item.unit_price.toFixed(2)} each</span>
                  </div>
                  <div className={styles.itemControls}>
                    <button
                      className={styles.qtyBtn}
                      onClick={() => updateItem(item.id, item.quantity - 1)}
                    >
                      <Minus size={14} />
                    </button>
                    <span className={styles.qty}>{item.quantity}</span>
                    <button
                      className={styles.qtyBtn}
                      onClick={() => updateItem(item.id, item.quantity + 1)}
                    >
                      <Plus size={14} />
                    </button>
                    <button className={styles.removeBtn} onClick={() => removeItem(item.id)}>
                      <Trash2 size={14} />
                    </button>
                  </div>
                  <div className={styles.itemTotal}>${item.item_total.toFixed(2)}</div>
                </div>
              ))}
            </div>

            <div className={styles.footer}>
              <div className={styles.subtotal}>
                <span>Subtotal</span>
                <span>${cart.subtotal.toFixed(2)}</span>
              </div>
              <p className={styles.taxNote}>Taxes and delivery fee calculated at checkout</p>
              <button className="btn btn-primary" style={{ width: '100%', padding: '0.875rem' }} onClick={handleCheckout}>
                Proceed to Checkout — ${cart.subtotal.toFixed(2)}
              </button>
            </div>
          </>
        )}
      </aside>
    </>
  );
}
