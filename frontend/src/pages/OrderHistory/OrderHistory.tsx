import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Clock, ChevronRight, Package } from 'lucide-react';
import { orderApi } from '../../api/orderApi';
import { Order } from '../../types';
import LoadingSpinner from '../../components/LoadingSpinner/LoadingSpinner';
import styles from './OrderHistory.module.css';

const STATUS_COLORS: Record<string, string> = {
  pending: 'badge-yellow',
  confirmed: 'badge-purple',
  preparing: 'badge-purple',
  out_for_delivery: 'badge-purple',
  delivered: 'badge-green',
  cancelled: '',
};

const STATUS_LABELS: Record<string, string> = {
  pending: 'Pending',
  confirmed: 'Confirmed',
  preparing: 'Preparing',
  out_for_delivery: 'On the Way',
  delivered: 'Delivered',
  cancelled: 'Cancelled',
};

export default function OrderHistory() {
  const [orders, setOrders] = useState<Order[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    orderApi.getAll().then(setOrders).finally(() => setLoading(false));
  }, []);

  if (loading) return <LoadingSpinner fullPage />;

  return (
    <div className={styles.page}>
      <div className="container">
        <h1 className={styles.title}>Order History</h1>

        {orders.length === 0 ? (
          <div className={styles.empty}>
            <Package size={64} className={styles.emptyIcon} />
            <h2>No orders yet</h2>
            <p>Your order history will appear here</p>
            <Link to="/" className="btn btn-primary">Browse Restaurants</Link>
          </div>
        ) : (
          <div className={styles.list}>
            {orders.map((order) => (
              <Link key={order.id} to={`/order/${order.id}`} className={styles.orderCard}>
                <div className={styles.orderHeader}>
                  <div>
                    <h3 className={styles.restaurantName}>{order.restaurant_name}</h3>
                    <p className={styles.orderDate}>
                      <Clock size={13} />
                      {order.placed_at ? new Date(order.placed_at).toLocaleDateString('en-US', {
                        year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit'
                      }) : 'N/A'}
                    </p>
                  </div>
                  <div className={styles.orderRight}>
                    <span className={`badge ${STATUS_COLORS[order.status] || 'badge-yellow'}`}>
                      {STATUS_LABELS[order.status] || order.status}
                    </span>
                    <span className={styles.orderTotal}>${order.total_amount.toFixed(2)}</span>
                    <ChevronRight size={18} className={styles.chevron} />
                  </div>
                </div>
                <div className={styles.orderItems}>
                  {order.items.map((item) => (
                    <span key={item.id} className={styles.orderItemChip}>
                      {item.quantity}x {item.item_name}
                    </span>
                  ))}
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
