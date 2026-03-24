import { Link, useNavigate } from 'react-router-dom';
import { ShoppingCart, User, LogOut, UtensilsCrossed, History, Settings } from 'lucide-react';
import { useAuthStore } from '../../store/authStore';
import { useCartStore } from '../../store/cartStore';
import styles from './Navbar.module.css';

export default function Navbar() {
  const { isAuthenticated, user, logout } = useAuthStore();
  const { itemCount, openCart } = useCartStore();
  const navigate = useNavigate();
  const count = itemCount();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <nav className={styles.navbar}>
      <div className={styles.inner}>
        <Link to="/" className={styles.logo}>
          <UtensilsCrossed size={24} />
          <span>AliEATS</span>
        </Link>

        <div className={styles.actions}>
          {isAuthenticated ? (
            <>
              <Link to="/orders" className={styles.iconBtn} title="Order History">
                <History size={20} />
              </Link>

              <button className={styles.cartBtn} onClick={openCart} title="Cart">
                <ShoppingCart size={20} />
                {count > 0 && <span className={styles.badge}>{count}</span>}
              </button>

              <div className={styles.userMenu}>
                {user?.avatar_url ? (
                  <img src={user.avatar_url} alt={user.full_name} className={styles.avatar} />
                ) : (
                  <div className={styles.avatarPlaceholder}>
                    {user?.full_name?.charAt(0).toUpperCase()}
                  </div>
                )}
                <div className={styles.dropdown}>
                  <div className={styles.dropdownHeader}>
                    <strong>{user?.full_name}</strong>
                    <small>{user?.email}</small>
                  </div>
                  <Link to="/profile" className={styles.dropdownItem}>
                    <Settings size={16} /> Settings
                  </Link>
                  <button className={styles.dropdownItem} onClick={handleLogout}>
                    <LogOut size={16} /> Sign Out
                  </button>
                </div>
              </div>
            </>
          ) : (
            <>
              <Link to="/login" className="btn btn-ghost">Sign In</Link>
              <Link to="/register" className="btn btn-primary">Get Started</Link>
            </>
          )}
        </div>
      </div>
    </nav>
  );
}
