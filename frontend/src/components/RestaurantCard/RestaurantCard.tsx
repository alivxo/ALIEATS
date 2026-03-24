import { Link } from 'react-router-dom';
import { Star, Clock, DollarSign, MapPin } from 'lucide-react';
import { Restaurant } from '../../types';
import { restaurantApi } from '../../api/restaurantApi';
import styles from './RestaurantCard.module.css';

interface Props {
  restaurant: Restaurant;
}

const PRICE_LABELS = ['', '$', '$$', '$$$', '$$$$'];

export default function RestaurantCard({ restaurant }: Props) {
  const imgSrc = restaurant.photo_reference
    ? restaurantApi.photoUrl(restaurant.photo_reference, 600)
    : `https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=600&q=80`;

  return (
    <Link to={`/restaurant/${restaurant.id}`} className={styles.card}>
      <div className={styles.imageWrapper}>
        <img
          src={imgSrc}
          alt={restaurant.name}
          className={styles.image}
          onError={(e) => {
            (e.target as HTMLImageElement).src =
              'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=600&q=80';
          }}
        />
        <div className={styles.badges}>
          {restaurant.is_open_now !== undefined && (
            <span className={`badge ${restaurant.is_open_now ? 'badge-green' : 'badge-yellow'}`}>
              {restaurant.is_open_now ? 'Open Now' : 'Closed'}
            </span>
          )}
          {restaurant.food_type && (
            <span className="badge badge-purple">{restaurant.food_type}</span>
          )}
        </div>
      </div>

      <div className={styles.body}>
        <h3 className={styles.name}>{restaurant.name}</h3>

        <div className={styles.meta}>
          {restaurant.rating && (
            <span className={styles.metaItem}>
              <Star size={14} fill="#f59e0b" stroke="#f59e0b" />
              {restaurant.rating.toFixed(1)}
              {restaurant.total_ratings && (
                <span className={styles.ratingCount}>({restaurant.total_ratings.toLocaleString()})</span>
              )}
            </span>
          )}

          {restaurant.price_level && (
            <span className={styles.metaItem}>
              <DollarSign size={14} />
              {PRICE_LABELS[restaurant.price_level]}
            </span>
          )}

          <span className={styles.metaItem}>
            <Clock size={14} />
            20-35 min
          </span>
        </div>

        {restaurant.address && (
          <div className={styles.address}>
            <MapPin size={13} />
            <span>{restaurant.address}</span>
          </div>
        )}
      </div>
    </Link>
  );
}
