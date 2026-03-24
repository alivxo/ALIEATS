import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Star, Clock, Phone, Globe, MapPin, ChevronLeft, Plus, DollarSign } from 'lucide-react';
import toast from 'react-hot-toast';
import { restaurantApi } from '../../api/restaurantApi';
import { useCartStore } from '../../store/cartStore';
import { useAuthStore } from '../../store/authStore';
import { Restaurant, MenuItem } from '../../types';
import LoadingSpinner from '../../components/LoadingSpinner/LoadingSpinner';
import styles from './RestaurantDetail.module.css';

const PRICE_LABELS = ['', '$', '$$', '$$$', '$$$$'];

export default function RestaurantDetail() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { isAuthenticated } = useAuthStore();
  const { addItem, loading: cartLoading } = useCartStore();

  const [restaurant, setRestaurant] = useState<Restaurant | null>(null);
  const [menu, setMenu] = useState<Record<string, MenuItem[]>>({});
  const [loading, setLoading] = useState(true);
  const [activePhoto, setActivePhoto] = useState(0);
  const [addingItem, setAddingItem] = useState<number | null>(null);

  useEffect(() => {
    if (!id) return;
    Promise.all([restaurantApi.getById(Number(id)), restaurantApi.getMenu(Number(id))])
      .then(([rest, menuData]) => {
        setRestaurant(rest);
        setMenu(menuData.categories || {});
      })
      .catch(() => toast.error('Failed to load restaurant'))
      .finally(() => setLoading(false));
  }, [id]);

  const handleAddToCart = async (item: MenuItem) => {
    if (!isAuthenticated) {
      toast.error('Please sign in to add items to cart');
      navigate('/login');
      return;
    }
    setAddingItem(item.id);
    try {
      await addItem(item.id, 1);
      toast.success(`${item.name} added to cart!`);
    } catch (err: any) {
      toast.error(err.response?.data?.detail || 'Failed to add item');
    } finally {
      setAddingItem(null);
    }
  };

  if (loading) return <LoadingSpinner fullPage />;
  if (!restaurant) return <div className="page-loading"><p>Restaurant not found</p></div>;

  const allPhotos = restaurant.photos?.length
    ? restaurant.photos
    : restaurant.photo_reference
    ? [restaurant.photo_reference]
    : [];

  return (
    <div className={styles.page}>
      {/* Photo Gallery */}
      <div className={styles.gallery}>
        <div className={styles.mainPhoto}>
          {allPhotos.length > 0 ? (
            <img
              src={restaurantApi.photoUrl(allPhotos[activePhoto], 1200)}
              alt={restaurant.name}
              className={styles.mainImg}
              onError={(e) => {
                (e.target as HTMLImageElement).src =
                  'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=1200&q=80';
              }}
            />
          ) : (
            <img
              src="https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=1200&q=80"
              alt={restaurant.name}
              className={styles.mainImg}
            />
          )}
          <button className={styles.backBtn} onClick={() => navigate(-1)}>
            <ChevronLeft size={20} /> Back
          </button>
        </div>

        {allPhotos.length > 1 && (
          <div className={styles.thumbs}>
            {allPhotos.map((ref, i) => (
              <button key={i} className={`${styles.thumb} ${i === activePhoto ? styles.thumbActive : ''}`} onClick={() => setActivePhoto(i)}>
                <img src={restaurantApi.photoUrl(ref, 200)} alt="" className={styles.thumbImg} />
              </button>
            ))}
          </div>
        )}
      </div>

      <div className="container">
        <div className={styles.layout}>
          {/* Main Content */}
          <div className={styles.main}>
            {/* Restaurant Info */}
            <div className={styles.infoCard}>
              <div className={styles.infoHeader}>
                <div>
                  <h1 className={styles.name}>{restaurant.name}</h1>
                  <div className={styles.tags}>
                    {restaurant.food_type && (
                      <span className="badge badge-purple">{restaurant.food_type}</span>
                    )}
                    {restaurant.price_level && (
                      <span className="badge badge-purple">{PRICE_LABELS[restaurant.price_level]}</span>
                    )}
                    {restaurant.is_open_now !== undefined && (
                      <span className={`badge ${restaurant.is_open_now ? 'badge-green' : 'badge-yellow'}`}>
                        {restaurant.is_open_now ? 'Open Now' : 'Closed'}
                      </span>
                    )}
                  </div>
                </div>
                {restaurant.rating && (
                  <div className={styles.rating}>
                    <Star size={20} fill="#f59e0b" stroke="#f59e0b" />
                    <span className={styles.ratingValue}>{restaurant.rating.toFixed(1)}</span>
                    <span className={styles.ratingCount}>({restaurant.total_ratings?.toLocaleString()})</span>
                  </div>
                )}
              </div>

              <div className={styles.infoGrid}>
                {restaurant.address && (
                  <div className={styles.infoItem}>
                    <MapPin size={16} className={styles.infoIcon} />
                    <span>{restaurant.address}</span>
                  </div>
                )}
                {restaurant.phone && (
                  <div className={styles.infoItem}>
                    <Phone size={16} className={styles.infoIcon} />
                    <a href={`tel:${restaurant.phone}`}>{restaurant.phone}</a>
                  </div>
                )}
                {restaurant.website && (
                  <div className={styles.infoItem}>
                    <Globe size={16} className={styles.infoIcon} />
                    <a href={restaurant.website} target="_blank" rel="noopener noreferrer">
                      {new URL(restaurant.website).hostname}
                    </a>
                  </div>
                )}
              </div>

              {restaurant.opening_hours && restaurant.opening_hours.length > 0 && (
                <div className={styles.hours}>
                  <h3 className={styles.hoursTitle}>
                    <Clock size={16} /> Hours
                  </h3>
                  <ul className={styles.hoursList}>
                    {restaurant.opening_hours.map((h, i) => (
                      <li key={i} className={styles.hoursItem}>{h}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>

            {/* Menu */}
            <div className={styles.menuSection}>
              <h2 className={styles.menuTitle}>Menu</h2>
              {Object.keys(menu).length === 0 ? (
                <div className={styles.noMenu}>
                  <p>Menu information not available yet.</p>
                  <p className={styles.noMenuSub}>Check back soon or visit the restaurant directly.</p>
                </div>
              ) : (
                Object.entries(menu).map(([category, items]) => (
                  <div key={category} className={styles.category}>
                    <h3 className={styles.categoryName}>{category}</h3>
                    <div className={styles.menuItems}>
                      {items.map((item) => (
                        <div key={item.id} className={styles.menuItem}>
                          <div className={styles.menuItemInfo}>
                            <h4 className={styles.itemName}>{item.name}</h4>
                            {item.description && (
                              <p className={styles.itemDesc}>{item.description}</p>
                            )}
                            {item.ingredients && (
                              <p className={styles.itemIngredients}>
                                <strong>Ingredients:</strong> {item.ingredients}
                              </p>
                            )}
                            <div className={styles.itemPrice}>${item.price.toFixed(2)}</div>
                          </div>
                          {item.image_url && (
                            <div className={styles.menuItemImgWrapper}>
                              <img src={item.image_url} alt={item.name} className={styles.menuItemImg} />
                            </div>
                          )}
                          <button
                            className={styles.addBtn}
                            onClick={() => handleAddToCart(item)}
                            disabled={addingItem === item.id}
                          >
                            {addingItem === item.id ? (
                              <span className="spinner" style={{ width: 16, height: 16, borderWidth: 2 }} />
                            ) : (
                              <Plus size={16} />
                            )}
                            Add
                          </button>
                        </div>
                      ))}
                    </div>
                  </div>
                ))
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
