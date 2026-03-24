import { useState, useEffect, useCallback } from 'react';
import { MapPin, Search, Loader } from 'lucide-react';
import toast from 'react-hot-toast';
import { restaurantApi } from '../../api/restaurantApi';
import { Restaurant } from '../../types';
import RestaurantCard from '../../components/RestaurantCard/RestaurantCard';
import LoadingSpinner from '../../components/LoadingSpinner/LoadingSpinner';
import styles from './Home.module.css';

const CATEGORIES = ['All', 'Pizza', 'Burgers', 'Sushi', 'Chinese', 'Mexican', 'Italian', 'Indian', 'Thai', 'Cafe'];

export default function Home() {
  const [restaurants, setRestaurants] = useState<Restaurant[]>([]);
  const [loading, setLoading] = useState(false);
  const [locationError, setLocationError] = useState('');
  const [coords, setCoords] = useState<{ lat: number; lng: number } | null>(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [activeCategory, setActiveCategory] = useState('All');
  const [locating, setLocating] = useState(false);

  const fetchRestaurants = useCallback(async (lat: number, lng: number, q = '') => {
    setLoading(true);
    try {
      const data = await restaurantApi.search(lat, lng, 3000, q);
      setRestaurants(data);
    } catch {
      toast.error('Failed to load restaurants');
    } finally {
      setLoading(false);
    }
  }, []);

  const getLocation = useCallback(() => {
    setLocating(true);
    setLocationError('');
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        const { latitude, longitude } = pos.coords;
        setCoords({ lat: latitude, lng: longitude });
        fetchRestaurants(latitude, longitude, activeCategory === 'All' ? '' : activeCategory);
        setLocating(false);
      },
      () => {
        setLocationError('Location access denied. Showing restaurants in New York.');
        // Fallback to NYC
        const fallback = { lat: 40.7128, lng: -74.006 };
        setCoords(fallback);
        fetchRestaurants(fallback.lat, fallback.lng, '');
        setLocating(false);
      }
    );
  }, [activeCategory, fetchRestaurants]);

  useEffect(() => {
    getLocation();
  }, []);

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (!coords) return;
    fetchRestaurants(coords.lat, coords.lng, searchQuery);
  };

  const handleCategory = (cat: string) => {
    setActiveCategory(cat);
    if (!coords) return;
    fetchRestaurants(coords.lat, coords.lng, cat === 'All' ? '' : cat);
  };

  return (
    <div className={styles.page}>
      {/* Hero Banner */}
      <div className={styles.hero}>
        <div className={styles.heroContent}>
          <h1 className={styles.heroTitle}>
            Hungry? <span>We've got you.</span>
          </h1>
          <p className={styles.heroSubtitle}>
            Discover restaurants near you and get food delivered fast
          </p>

          <form onSubmit={handleSearch} className={styles.searchBar}>
            <div className={styles.searchInput}>
              <Search size={18} className={styles.searchIcon} />
              <input
                type="text"
                placeholder="Search cuisines, restaurants..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className={styles.input}
              />
            </div>
            <button type="submit" className="btn btn-primary" style={{ padding: '0.75rem 1.5rem' }}>
              Search
            </button>
          </form>

          <button className={styles.locationBtn} onClick={getLocation} disabled={locating}>
            {locating ? <Loader size={16} className={styles.spin} /> : <MapPin size={16} />}
            {locating ? 'Finding your location...' : 'Use my location'}
          </button>

          {locationError && <p className={styles.locationError}>{locationError}</p>}
        </div>
      </div>

      <div className="container">
        {/* Category Pills */}
        <div className={styles.categories}>
          {CATEGORIES.map((cat) => (
            <button
              key={cat}
              className={`${styles.categoryPill} ${activeCategory === cat ? styles.active : ''}`}
              onClick={() => handleCategory(cat)}
            >
              {cat}
            </button>
          ))}
        </div>

        {/* Restaurant Grid */}
        <section className={styles.section}>
          <div className={styles.sectionHeader}>
            <h2 className={styles.sectionTitle}>
              {activeCategory === 'All' ? 'Restaurants Near You' : `${activeCategory} Restaurants`}
            </h2>
            {restaurants.length > 0 && (
              <span className={styles.count}>{restaurants.length} found</span>
            )}
          </div>

          {loading ? (
            <div className={styles.loadingGrid}>
              {Array.from({ length: 8 }).map((_, i) => (
                <div key={i} className={styles.skeleton} />
              ))}
            </div>
          ) : restaurants.length > 0 ? (
            <div className={styles.grid}>
              {restaurants.map((r) => (
                <RestaurantCard key={r.id} restaurant={r} />
              ))}
            </div>
          ) : (
            <div className={styles.empty}>
              <p>No restaurants found. Try a different search or location.</p>
              <button className="btn btn-secondary" onClick={getLocation}>
                <MapPin size={16} /> Refresh Location
              </button>
            </div>
          )}
        </section>
      </div>
    </div>
  );
}
