import { useState, useEffect, useRef } from 'react';
import { useParams, Link } from 'react-router-dom';
import { CheckCircle, Clock, MapPin, Package, ChefHat, Bike, Home, Star } from 'lucide-react';
import toast from 'react-hot-toast';
import { orderApi } from '../../api/orderApi';
import { Order, OrderStatus } from '../../types';
import MapView from '../../components/MapView/MapView';
import LoadingSpinner from '../../components/LoadingSpinner/LoadingSpinner';
import styles from './OrderConfirmation.module.css';

const STATUS_STEPS = [
  { key: 'pending', label: 'Order Placed', icon: CheckCircle },
  { key: 'confirmed', label: 'Confirmed', icon: Package },
  { key: 'preparing', label: 'Preparing', icon: ChefHat },
  { key: 'out_for_delivery', label: 'On the Way', icon: Bike },
  { key: 'delivered', label: 'Delivered', icon: Home },
];

const STATUS_INDEX: Record<string, number> = {
  pending: 0, confirmed: 1, preparing: 2, out_for_delivery: 3, delivered: 4,
};

export default function OrderConfirmation() {
  const { id } = useParams<{ id: string }>();
  const [order, setOrder] = useState<Order | null>(null);
  const [status, setStatus] = useState<OrderStatus | null>(null);
  const [loading, setLoading] = useState(true);
  const intervalRef = useRef<ReturnType<typeof setInterval> | null>(null);

  useEffect(() => {
    if (!id) return;
    orderApi.getById(Number(id)).then(setOrder).finally(() => setLoading(false));
    orderApi.getStatus(Number(id)).then(setStatus);

    // Poll every 10 seconds
    intervalRef.current = setInterval(async () => {
      try {
        const s = await orderApi.getStatus(Number(id));
        setStatus(s);
        if (s.status === 'delivered') {
          clearInterval(intervalRef.current!);
          toast.success('Your order has been delivered!');
        }
      } catch {}
    }, 10000);

    return () => { if (intervalRef.current) clearInterval(intervalRef.current); };
  }, [id]);

  if (loading) return <LoadingSpinner fullPage />;
  if (!order) return <div className="page-loading"><p>Order not found</p></div>;

  const currentStep = STATUS_INDEX[status?.status ?? order.status] ?? 0;
  const isDelivered = (status?.status ?? order.status) === 'delivered';
  const estimatedTime = status?.estimated_minutes ?? order.estimated_minutes;

  return (
    <div className={styles.page}>
      <div className="container">
        {/* Success Banner */}
        <div className={styles.banner}>
          <div className={styles.bannerIcon}>
            <CheckCircle size={40} color="white" />
          </div>
          <div>
            <h1 className={styles.bannerTitle}>
              {isDelivered ? 'Order Delivered!' : 'Order Confirmed!'}
            </h1>
            <p className={styles.bannerSub}>Order #{order.id} • {order.restaurant_name}</p>
          </div>
          {!isDelivered && estimatedTime && (
            <div className={styles.eta}>
              <Clock size={18} />
              <span>{estimatedTime} min ETA</span>
            </div>
          )}
        </div>

        <div className={styles.layout}>
          {/* Tracking Steps */}
          <div className={styles.left}>
            <div className={styles.card}>
              <h2 className={styles.cardTitle}>Order Tracking</h2>
              <div className={styles.steps}>
                {STATUS_STEPS.map((step, i) => {
                  const Icon = step.icon;
                  const done = i < currentStep;
                  const active = i === currentStep;
                  return (
                    <div key={step.key} className={styles.step}>
                      <div className={styles.stepLeft}>
                        <div className={`${styles.stepIcon} ${done ? styles.done : active ? styles.active : ''}`}>
                          <Icon size={18} />
                        </div>
                        {i < STATUS_STEPS.length - 1 && (
                          <div className={`${styles.stepLine} ${done ? styles.doneLine : ''}`} />
                        )}
                      </div>
                      <div className={styles.stepContent}>
                        <span className={`${styles.stepLabel} ${active ? styles.activeLabel : done ? styles.doneLabel : ''}`}>
                          {step.label}
                        </span>
                        {active && !isDelivered && (
                          <span className={styles.stepStatus}>In progress...</span>
                        )}
                        {done && <span className={styles.stepStatus}>Complete</span>}
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>

            {/* Order Details */}
            <div className={styles.card}>
              <h2 className={styles.cardTitle}>Order Details</h2>
              <div className={styles.orderItems}>
                {order.items.map((item) => (
                  <div key={item.id} className={styles.orderItem}>
                    <span className={styles.orderItemQty}>{item.quantity}x</span>
                    <span className={styles.orderItemName}>{item.item_name}</span>
                    <span className={styles.orderItemPrice}>${item.subtotal.toFixed(2)}</span>
                  </div>
                ))}
              </div>

              <div className={styles.totals}>
                <div className={styles.totalRow}>
                  <span>Subtotal</span>
                  <span>${order.subtotal.toFixed(2)}</span>
                </div>
                <div className={styles.totalRow}>
                  <span>Delivery Fee</span>
                  <span>${order.delivery_fee.toFixed(2)}</span>
                </div>
                <div className={styles.totalRow}>
                  <span>Tax</span>
                  <span>${order.tax_amount.toFixed(2)}</span>
                </div>
                <div className={`${styles.totalRow} ${styles.grandTotal}`}>
                  <span>Total Charged</span>
                  <span>${order.total_amount.toFixed(2)}</span>
                </div>
              </div>

              <div className={styles.deliveryAddress}>
                <MapPin size={16} className={styles.addressIcon} />
                <div>
                  <div className={styles.addressLabel}>Delivering to</div>
                  <div className={styles.addressText}>{order.delivery_address}</div>
                </div>
              </div>
            </div>

            <div className={styles.actions}>
              <Link to="/" className="btn btn-secondary" style={{ flex: 1, justifyContent: 'center' }}>
                Order More Food
              </Link>
              <Link to="/orders" className="btn btn-outline" style={{ flex: 1, justifyContent: 'center' }}>
                Order History
              </Link>
            </div>
          </div>

          {/* Map */}
          <div className={styles.right}>
            <div className={styles.mapCard}>
              <h2 className={styles.cardTitle}>Live Tracking</h2>
              {status?.restaurant_lat ? (
                <>
                  <div className={styles.mapContainer}>
                    <MapView
                      restaurantLat={status.restaurant_lat}
                      restaurantLng={status.restaurant_lng}
                      deliveryLat={status.delivery_lat}
                      deliveryLng={status.delivery_lng}
                      driverLat={status.driver_lat}
                      driverLng={status.driver_lng}
                    />
                  </div>
                  <div className={styles.mapLegend}>
                    <span>🍽️ Restaurant</span>
                    <span>🛵 Driver</span>
                    <span>🏠 You</span>
                  </div>
                </>
              ) : (
                <div className={styles.noMap}>
                  <MapPin size={40} className={styles.noMapIcon} />
                  <p>Map tracking will appear once driver is assigned</p>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
