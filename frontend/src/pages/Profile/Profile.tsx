import { useState, useRef } from 'react';
import { Camera, Save, User, Phone, MapPin, Mail } from 'lucide-react';
import toast from 'react-hot-toast';
import { useAuthStore } from '../../store/authStore';
import { userApi } from '../../api/userApi';
import styles from './Profile.module.css';

export default function Profile() {
  const { user, updateUser } = useAuthStore();
  const fileRef = useRef<HTMLInputElement>(null);
  const [saving, setSaving] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [form, setForm] = useState({
    full_name: user?.full_name || '',
    phone: user?.phone || '',
    address_line: user?.address_line || '',
    city: user?.city || '',
    state: user?.state || '',
    zip_code: user?.zip_code || '',
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setForm((f) => ({ ...f, [e.target.name]: e.target.value }));
  };

  const handleSave = async () => {
    setSaving(true);
    try {
      const updated = await userApi.updateMe(form);
      updateUser(updated);
      toast.success('Profile updated!');
    } catch {
      toast.error('Failed to update profile');
    } finally {
      setSaving(false);
    }
  };

  const handleAvatarChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    if (file.size > 5 * 1024 * 1024) {
      toast.error('Image must be smaller than 5MB');
      return;
    }
    setUploading(true);
    try {
      const updated = await userApi.uploadAvatar(file);
      updateUser(updated);
      toast.success('Profile picture updated!');
    } catch {
      toast.error('Failed to upload picture');
    } finally {
      setUploading(false);
    }
  };

  const handleRemoveAvatar = async () => {
    try {
      const updated = await userApi.deleteAvatar();
      updateUser(updated);
      toast.success('Profile picture removed');
    } catch {
      toast.error('Failed to remove picture');
    }
  };

  return (
    <div className={styles.page}>
      <div className="container">
        <h1 className={styles.title}>Profile Settings</h1>

        <div className={styles.layout}>
          {/* Avatar Card */}
          <div className={styles.avatarCard}>
            <div className={styles.avatarSection}>
              <div className={styles.avatarWrapper}>
                {user?.avatar_url ? (
                  <img src={user.avatar_url} alt={user.full_name} className={styles.avatar} />
                ) : (
                  <div className={styles.avatarPlaceholder}>
                    <User size={40} color="var(--color-primary)" />
                  </div>
                )}
                <button
                  className={styles.cameraBtn}
                  onClick={() => fileRef.current?.click()}
                  disabled={uploading}
                >
                  {uploading ? (
                    <span className="spinner" style={{ width: 16, height: 16, borderWidth: 2, borderTopColor: 'white' }} />
                  ) : (
                    <Camera size={16} color="white" />
                  )}
                </button>
                <input
                  ref={fileRef}
                  type="file"
                  accept="image/*"
                  style={{ display: 'none' }}
                  onChange={handleAvatarChange}
                />
              </div>
              <h2 className={styles.avatarName}>{user?.full_name}</h2>
              <p className={styles.avatarEmail}>{user?.email}</p>
              {user?.avatar_url && (
                <button className="btn btn-ghost" style={{ fontSize: '0.8125rem', color: 'var(--color-error)' }} onClick={handleRemoveAvatar}>
                  Remove photo
                </button>
              )}
            </div>
            <p className={styles.avatarHint}>Click the camera icon to upload a new profile picture (max 5MB)</p>
          </div>

          {/* Info Card */}
          <div className={styles.infoCard}>
            <h2 className={styles.cardTitle}>Personal Information</h2>

            <div className={styles.formGrid}>
              <div className="form-group">
                <label className="form-label">
                  <User size={14} /> Full Name
                </label>
                <input name="full_name" className="form-input" value={form.full_name} onChange={handleChange} />
              </div>

              <div className="form-group">
                <label className="form-label">
                  <Mail size={14} /> Email
                </label>
                <input className="form-input" value={user?.email || ''} disabled style={{ opacity: 0.6 }} />
              </div>

              <div className="form-group">
                <label className="form-label">
                  <Phone size={14} /> Phone
                </label>
                <input name="phone" type="tel" className="form-input" placeholder="+1 (555) 000-0000" value={form.phone} onChange={handleChange} />
              </div>
            </div>

            <h2 className={styles.cardTitle} style={{ marginTop: '1.5rem' }}>
              <MapPin size={18} /> Default Delivery Address
            </h2>

            <div className={styles.formGrid}>
              <div className="form-group" style={{ gridColumn: '1 / -1' }}>
                <label className="form-label">Street Address</label>
                <input name="address_line" className="form-input" placeholder="123 Main St" value={form.address_line} onChange={handleChange} />
              </div>

              <div className="form-group">
                <label className="form-label">City</label>
                <input name="city" className="form-input" placeholder="New York" value={form.city} onChange={handleChange} />
              </div>

              <div className="form-group">
                <label className="form-label">State</label>
                <input name="state" className="form-input" placeholder="NY" value={form.state} onChange={handleChange} />
              </div>

              <div className="form-group">
                <label className="form-label">ZIP Code</label>
                <input name="zip_code" className="form-input" placeholder="10001" value={form.zip_code} onChange={handleChange} />
              </div>
            </div>

            <button
              className="btn btn-primary"
              style={{ marginTop: '1.5rem', padding: '0.75rem 2rem' }}
              onClick={handleSave}
              disabled={saving}
            >
              {saving ? (
                <><span className="spinner" style={{ width: 18, height: 18, borderWidth: 2 }} /> Saving...</>
              ) : (
                <><Save size={18} /> Save Changes</>
              )}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
